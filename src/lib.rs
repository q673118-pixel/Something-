//! Steve Crawler native runtime for the Starling 0.9.3 test branch.
//! Entity behavior and the custom renderer are added in subsequent implementation steps.

use mod_api::{self, Hooks};

#[derive(Default)]
struct SteveCrawler;

#[mod_api::sunrise_mod]
impl Hooks for SteveCrawler {}
