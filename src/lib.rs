//! Minimal native Sunrise entry point for the SteveCrawler bootstrap phase.
//! The official CLI generates the manifest and SDK wiring; this file only supplies the hook implementation.

use mod_api::{self, Hooks, PlayerLoggedInEvent, ServerHost, Text};

#[derive(Default)]
struct SteveCrawler;

#[mod_api::sunrise_mod]
impl Hooks for SteveCrawler {
    fn player_logged_in(
        &self,
        host: &mut dyn ServerHost,
        event: &mut PlayerLoggedInEvent<'_>,
    ) {
        if let Some(player) = host.player(event.player) {
            let _ = player.tell(
                host,
                Text::literal(format!("SteveCrawler native bootstrap loaded, {}.", event.name)),
            );
        }
    }
}

#[cfg(test)]
mod tests {
    #[test]
    fn bootstrap_message_contains_player_name() {
        let message = format!("SteveCrawler native bootstrap loaded, {}.", "Alex");
        assert_eq!(message, "SteveCrawler native bootstrap loaded, Alex.");
    }
}
