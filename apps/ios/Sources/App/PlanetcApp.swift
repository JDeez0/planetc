import SwiftUI

/// The app has no surfaces yet (D-23). This entry point exists only so the reference render has
/// a host app to launch in; it shows the specimen, never a product flow.
@main
struct PlanetcApp: App {
    var body: some Scene {
        WindowGroup {
            SpecimenScreen(variant: .type)
                .preferredColorScheme(.dark)
        }
    }
}
