//! Native client/server behavior for the Something tarantula prototype.
use mod_api::client::widgets::{Button, Outcome, WidgetId, Widgets};
use mod_api::{
    self, ClientHost, ClientTickPreEvent, EntityPart, EntityRenderer, EntityRenderState, Flow,
    Goal, GoalContext, GoalFlags, GoalRegistrar, Hooks, HostSide, InputKeyEvent,
    InteractionResult, ItemPart, KeyAction, RegisterEntityRenderersEvent, RegistrationContext,
    Registrar, ScreenCharTypedPreEvent, ScreenKeyPressedPreEvent,
    ScreenMouseButtonPressedPreEvent, ScreenMouseButtonReleasedPreEvent,
    ScreenMouseDraggedPreEvent, ScreenRenderPostEvent, Text, UseItemEvent,
};
use std::sync::atomic::{AtomicBool, Ordering};
use std::sync::{Arc, Mutex};

const MOD_ID: &str = "something";
const SCREEN_ID: &str = "something:tarantula_whistle";

#[derive(Default)]
struct SomethingMod {
    screen: Mutex<Option<RadialScreen>>,
    close_screen: AtomicBool,
}

struct TarantulaWhistle;

#[mod_api::horizon_part]
impl ItemPart for TarantulaWhistle {
    fn use_item(
        &self,
        host: HostSide<'_>,
        _event: &mut UseItemEvent<'_>,
    ) -> Option<InteractionResult> {
        match host {
            HostSide::Client(host) => {
                let _ = host.mod_screen_open(SCREEN_ID);
                Some(InteractionResult::Success)
            }
            HostSide::Server(_) => Some(InteractionResult::SuccessServer),
        }
    }
}

const COMMANDS: [&str; 10] = [
    "FOLLOW", "STOP", "ROAM", "WAIT", "LOOK",
    "COME", "GUARD", "CALM", "SIT", "STATUS",
];

struct RadialScreen {
    widgets: Widgets,
    command_buttons: Vec<WidgetId>,
    close_button: WidgetId,
    selected: usize,
}

impl RadialScreen {
    fn new(width: f32, height: f32) -> Self {
        let mut widgets = Widgets::new();
        let center_x = width * 0.36;
        let center_y = height * 0.52;
        let radius = (height * 0.34).min(width * 0.22).max(34.0);
        let mut command_buttons = Vec::with_capacity(COMMANDS.len());

        for (index, label) in COMMANDS.iter().enumerate() {
            let angle = (index as f32) * std::f32::consts::TAU / 10.0
                - std::f32::consts::FRAC_PI_2;
            let x = center_x + angle.cos() * radius - 25.0;
            let y = center_y + angle.sin() * radius - 9.0;
            command_buttons.push(widgets.add_button(Button::new(
                [x, y, 50.0, 18.0],
                Text::literal(*label),
            )));
        }

        let panel_x = width * 0.66;
        let panel_width = (width * 0.31).max(76.0);
        let panel_y = height * 0.23;
        let panel_h = 19.0;
        let _title = widgets.add_button(Button::new(
            [panel_x, panel_y, panel_width, panel_h],
            Text::literal("TARANTULA"),
        ));
        let _species = widgets.add_button(Button::new(
            [panel_x, panel_y + 25.0, panel_width, panel_h],
            Text::literal("G. PULCHRIPES"),
        ));
        let _ai = widgets.add_button(Button::new(
            [panel_x, panel_y + 50.0, panel_width, panel_h],
            Text::literal("AI: AUTONOMOUS"),
        ));
        let _state = widgets.add_button(Button::new(
            [panel_x, panel_y + 75.0, panel_width, panel_h],
            Text::literal("STATE: EXPLORING"),
        ));
        let _placeholder = widgets.add_button(Button::new(
            [panel_x, panel_y + 100.0, panel_width, panel_h],
            Text::literal("COMMANDS: SOON"),
        ));
        let close_button = widgets.add_button(Button::new(
            [panel_x, panel_y + 130.0, panel_width, panel_h],
            Text::literal("CLOSE"),
        ));

        Self {
            widgets,
            command_buttons,
            close_button,
            selected: 0,
        }
    }
}

impl SomethingMod {
    fn input(
        &self,
        host: &dyn ClientHost,
        input: impl FnOnce(&mut Widgets) -> Outcome,
    ) -> Flow {
        if host.mod_screen() != Some(SCREEN_ID) {
            return Flow::Continue;
        }

        let mut guard = self.screen.lock().unwrap();
        let Some(screen) = guard.as_mut() else {
            return Flow::Continue;
        };

        let outcome = input(&mut screen.widgets);
        if let Outcome::Pressed(id) = outcome {
            if id == screen.close_button {
                self.close_screen.store(true, Ordering::Relaxed);
            } else if let Some(index) = screen.command_buttons.iter().position(|button| *button == id) {
                screen.selected = index;
            }
        }

        if outcome.handled() {
            Flow::Cancel
        } else {
            Flow::Continue
        }
    }
}

#[mod_api::horizon_mod]
impl Hooks for SomethingMod {
    fn register(&self, registrar: &mut dyn Registrar, _context: &RegistrationContext) {
        let whistle = registrar.item_key("something:tarantula_whistle");
        registrar.item_part(whistle, TarantulaWhistle);
        registrar.entity_part("something:tarantula", TarantulaGoals);
    }

    fn register_entity_renderers(
        &self,
        _context: &RegistrationContext,
        event: &mut RegisterEntityRenderersEvent<'_>,
    ) {
        event
            .renderers
            .register("something:tarantula".into(), Arc::new(TarantulaRenderer));
    }

    fn input_key(&self, host: &mut dyn ClientHost, event: &mut InputKeyEvent<'_>) {
        if event.action == KeyAction::Press
            && event.key == "key.keyboard.f8"
            && host.playing()
        {
            *self.screen.lock().unwrap() = None;
            let _ = host.mod_screen_open(SCREEN_ID);
        }
    }

    fn client_tick_pre(&self, host: &mut dyn ClientHost, _: &mut ClientTickPreEvent) {
        if self.close_screen.swap(false, Ordering::Relaxed) {
            host.mod_screen_close(SCREEN_ID);
        }
    }

    fn screen_render_post(
        &self,
        host: &dyn ClientHost,
        event: &mut ScreenRenderPostEvent<'_>,
    ) {
        if host.mod_screen() != Some(SCREEN_ID) {
            return;
        }

        let [width, height] = event.draw.size();
        let mut guard = self.screen.lock().unwrap();
        let screen = guard.get_or_insert_with(|| RadialScreen::new(width, height));

        event.draw.fill([0.0, 0.0, width, height], 0xE90A1018);
        let center_x = width * 0.36;
        let center_y = height * 0.52;
        event.draw.fill(
            [center_x - 24.0, center_y - 24.0, 48.0, 48.0],
            0xFF202E39,
        );
        event.draw.fill(
            [width * 0.64, height * 0.18, width * 0.34, height * 0.68],
            0xC018222C,
        );
        let _selected = screen.selected;
        let _ = screen
            .widgets
            .draw(&mut *event.draw, host, event.screen.mouse);
    }

    fn screen_mouse_button_pressed_pre(
        &self,
        host: &dyn ClientHost,
        event: &mut ScreenMouseButtonPressedPreEvent<'_>,
    ) -> Flow {
        let (at, button, modifiers) = (event.screen.mouse, event.button, event.modifiers);
        self.input(host, |widgets| widgets.mouse_pressed(host, at, button, modifiers))
    }

    fn screen_mouse_button_released_pre(
        &self,
        host: &dyn ClientHost,
        event: &mut ScreenMouseButtonReleasedPreEvent<'_>,
    ) -> Flow {
        let button = event.button;
        self.input(host, |widgets| widgets.mouse_released(button))
    }

    fn screen_mouse_dragged_pre(
        &self,
        host: &dyn ClientHost,
        event: &mut ScreenMouseDraggedPreEvent<'_>,
    ) -> Flow {
        let (at, button) = (event.screen.mouse, event.button);
        self.input(host, |widgets| widgets.mouse_dragged(host, at, button))
    }

    fn screen_key_pressed_pre(
        &self,
        host: &dyn ClientHost,
        event: &mut ScreenKeyPressedPreEvent<'_>,
    ) -> Flow {
        let (key, modifiers) = (event.key, event.modifiers);
        self.input(host, |widgets| widgets.key_pressed(host, key, modifiers))
    }

    fn screen_char_typed_pre(
        &self,
        host: &dyn ClientHost,
        event: &mut ScreenCharTypedPreEvent<'_>,
    ) -> Flow {
        let character = event.c;
        self.input(host, |widgets| widgets.char_typed(host, character))
    }
}

struct TarantulaGoals;

#[mod_api::horizon_part]
impl EntityPart for TarantulaGoals {
    fn register_goals(&self, goals: &mut GoalRegistrar<'_>) {
        goals.add_goal(8, ExploreGoal::default());
    }
}

#[derive(Default)]
struct ExploreGoal {
    ticks_left: u32,
    destination: [f64; 3],
}

impl Goal for ExploreGoal {
    fn flags(&self) -> GoalFlags {
        GoalFlags::MOVE.union(GoalFlags::LOOK)
    }

    fn can_use(&mut self, context: &mut GoalContext<'_>) -> bool {
        let Some(position) = context.mob().entity().position(context.host()) else {
            return false;
        };
        let dx = context.random().next_int_bound(9).unwrap_or(4) as f64 - 4.0;
        let dz = context.random().next_int_bound(9).unwrap_or(4) as f64 - 4.0;
        self.destination = [position[0] + dx, position[1], position[2] + dz];
        dx != 0.0 || dz != 0.0
    }

    fn start(&mut self, context: &mut GoalContext<'_>) {
        self.ticks_left = 70;
        let _ = context.move_to(self.destination, 0.36);
    }

    fn can_continue(&mut self, _context: &mut GoalContext<'_>) -> bool {
        self.ticks_left > 0
    }

    fn tick(&mut self, context: &mut GoalContext<'_>) {
        self.ticks_left = self.ticks_left.saturating_sub(1);
        context.look_at(self.destination);
    }

    fn stop(&mut self, context: &mut GoalContext<'_>) {
        context.stop_navigation();
    }
}

struct TarantulaRenderer;

impl EntityRenderer for TarantulaRenderer {
    fn submit(
        &self,
        entity: &EntityRenderState,
        draw: &mut dyn mod_api::BlockEntityDrawContext,
    ) -> Result<(), String> {
        draw.rotate_about([0.0, 1.0, 0.0], -entity.yaw, [0.0; 3]);
        let untextured = [None; 6];

        // Abdomen and carapace.
        draw.cube(
            [-0.17, 0.37, -0.36],
            [0.17, 0.63, -0.06],
            untextured,
            0x76503C,
        );
        draw.cube(
            [-0.145, 0.40, 0.015],
            [0.145, 0.585, 0.275],
            untextured,
            0x3F302A,
        );
        draw.cube(
            [-0.11, 0.54, 0.045],
            [0.11, 0.605, 0.22],
            untextured,
            0xC49A4C,
        );

        // Eight articulated-looking legs: paired inner/outer segments and golden knees.
        let leg_z = [-0.31_f32, -0.13, 0.08, 0.27];
        for (index, z) in leg_z.into_iter().enumerate() {
            for side in [-1.0_f32, 1.0_f32] {
                let phase = entity.age * 0.11 + index as f32 * 0.8 + if side < 0.0 { 0.0 } else { 1.4 };
                let lift = phase.sin() * 0.012;
                let y = 0.305 + lift;
                let inner = side * 0.13;
                let knee = side * 0.31;
                let tip = side * 0.49;

                draw.cube(
                    [inner.min(knee), y, z - 0.026],
                    [inner.max(knee), y + 0.045, z + 0.026],
                    untextured,
                    0x51392F,
                );
                draw.cube(
                    [knee.min(tip), y - 0.018, z - 0.021],
                    [knee.max(tip), y + 0.022, z + 0.021],
                    untextured,
                    0x6D4938,
                );
                draw.cube(
                    [knee - 0.035, y - 0.025, z - 0.033],
                    [knee + 0.035, y + 0.060, z + 0.033],
                    untextured,
                    0xD2AC59,
                );
            }
        }

        // Pedipalps and chelicerae.
        draw.cube([-0.075, 0.34, 0.24], [-0.025, 0.43, 0.37], untextured, 0x4B332A);
        draw.cube([0.025, 0.34, 0.24], [0.075, 0.43, 0.37], untextured, 0x4B332A);
        draw.cube([-0.055, 0.31, 0.29], [-0.015, 0.37, 0.40], untextured, 0xC49A4C);
        draw.cube([0.015, 0.31, 0.29], [0.055, 0.37, 0.40], untextured, 0xC49A4C);
        Ok(())
    }
}
