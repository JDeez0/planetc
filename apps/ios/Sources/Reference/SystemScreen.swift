import SwiftUI

/// The System, as a reference screen.
///
/// Two things are true of this file and must stay true. It is the **one** screen the phase
/// allows to exist as real code (D-23, narrowed by D-104), and it is a **pass**: it exists so
/// type, colour, composition and feel can be judged at real values on a real device render
/// (D-109), not so its layout can be argued about in the abstract.
///
/// Pass 2 obeys the founder's description rather than my first reading of it
/// (DESCRIPTION.md §4b): the sun sits in the **upper third**, orbits are **ovals at differing
/// angles**, some planets pass **behind** the sun and some in front, every planet is **always on
/// screen** and the whole system **contracts** as planets accrue, and the lifetime counter sits
/// **top right**.
enum SystemVariant: String, CaseIterable, Sendable {
    case empty
    case six
    case twentyFive
    case arcMidFlight
}

struct SystemScreen: View {
    var variant: SystemVariant
    var canvas: CGSize = CGSize(width: Layout.width, height: Layout.height)
    /// Onboarding hides the tab bar; the app shows it (DESCRIPTION Part 1, S9).
    var showsChrome: Bool = false
    /// The colourway the user picked. The sun is their icon, so this is also the sun's colour
    /// (D-29, D-119) — blue until they choose otherwise.
    var sunColour: Color = Tokens.Palette.planet1

    private var planetCount: Int {
        switch variant {
        case .empty: 0
        case .six, .arcMidFlight: 6
        case .twentyFive: 25
        }
    }

    private var centre: CGPoint {
        CGPoint(x: canvas.width / 2, y: canvas.height * Tokens.Sun.y)
    }

    var body: some View {
        let field = PlanetField.placements(count: planetCount, centre: centre)
        let behind = field.filter { !$0.inFront }

        ZStack {
            Tokens.Palette.base
            StarField(size: canvas)

            // Behind the sun: the orbit's far side. Depth is a design tool, not a nicety
            // (DESCRIPTION §4b, #18).
            OrbitRing(planet: behind.first, centre: centre)
            ForEach(Array(behind.enumerated()), id: \.offset) { entry in
                PlanetBody(
                    radius: entry.element.radius,
                    colour: entry.element.colour,
                    isSpent: entry.element.isSpent
                )
                .position(entry.element.point)
            }

            SunBody(colour: sunColour).position(centre)

            // In front of the sun.
            ForEach(Array(field.filter(\.inFront).enumerated()), id: \.offset) { entry in
                PlanetBody(
                    radius: entry.element.radius,
                    colour: entry.element.colour,
                    isSpent: entry.element.isSpent
                )
                .position(entry.element.point)
            }
            ForEach(Array(field.filter(\.inFront).enumerated()), id: \.offset) { entry in
                OrbitRing(planet: entry.element, centre: centre)
            }

            if variant == .arcMidFlight, let target = field.first(where: \.inFront) {
                FlightArc(from: target.point, to: centre, radius: target.radius)
            }

            SystemCounter()

            if showsChrome {
                VStack {
                    Spacer()
                    TabBar()
                }
            }
        }
        .frame(width: canvas.width, height: canvas.height)
        .clipped()
    }

}

/// Lifetime points, top right (DESCRIPTION §9 #6): the number, and the multiplier under it.
///
/// **One element, one definition.** It was private to `SystemScreen`, which meant a screen that showed
/// the System without being `SystemScreen` — S6, where the planet is being born — had no score at all.
/// The founder's instruction is that every screen showing the System shows it (D-201), so it is a view
/// of its own and the screens that draw a System compose it rather than restate it.
struct SystemCounter: View {
    var body: some View {
        VStack(alignment: .trailing, spacing: 0) {
            Text("1,284")
                .typeStyle(Tokens.TypeScale.counter, weight: Tokens.TypeScale.Weight.semibold)
            Text("2×")
                .typeStyle(
                    Tokens.TypeScale.counter.scaled(0.62),
                    weight: Tokens.TypeScale.Weight.medium,
                    color: Tokens.Palette.textMuted
                )
        }
        .padding(.horizontal, Tokens.Chrome.gutter)
        .padding(.top, Tokens.Chrome.topAir)
        .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topTrailing)
    }
}

/// The light the sun gives off — a soft radial falloff at 2.9 × its diameter, drawn as a shape rather
/// than a Core Animation shadow, which would be a placeholder in an `ImageRenderer` capture
/// (PLANNING.md §1.2).
///
/// It is its own view because **the face keeps it too**: S6's sun is the user's icon, drawn with its
/// arcs, and it sits inside the System, so it needs the System's light without the System's sphere
/// replacement (founder, 6 Dec; D-201).
struct SunGlow: View {
    var colour: Color = Tokens.Palette.planet1
    var diameter: CGFloat = Tokens.Sun.diameter

    var body: some View {
        Circle()
            .fill(
                RadialGradient(
                    gradient: Gradient(colors: [colour.opacity(0.22), colour.opacity(0)]),
                    center: .center,
                    startRadius: diameter * 0.5,
                    endRadius: diameter * 1.45
                )
            )
            .frame(width: diameter * 2.9, height: diameter * 2.9)
            .allowsHitTesting(false)
    }
}

// MARK: - the field

struct PlanetPlacement: Sendable {
    let point: CGPoint
    let radius: CGFloat
    let colour: Color
    let isSpent: Bool
    /// Front of the sun or behind it (DESCRIPTION §4b, #18).
    let inFront: Bool
    /// The orbit this planet rides, for drawing its ring.
    let rx: CGFloat
    let ry: CGFloat
    let tilt: CGFloat
}

enum PlanetField {
    /// Every planet is always on screen and the system contracts as it fills (DESCRIPTION §4b,
    /// #19). `orbit.aspect` and `orbit.tilt` are still open (S3); this is their first reading.
    static func placements(count: Int, centre: CGPoint) -> [PlanetPlacement] {
        guard count > 0 else { return [] }
        var rng = Seeded(seed: 20_261_127)

        let contract = 1 - 0.30 * max(0, CGFloat(count - 1) / 24)

        return (0..<count).map { index in
            let t = count == 1 ? 0 : CGFloat(index) / CGFloat(count - 1)
            let rx = (Tokens.Orbit.radiusInner
                + (Tokens.Orbit.radiusOuter - Tokens.Orbit.radiusInner) * t) * contract
            let ry = rx * Tokens.Orbit.aspect
            let tilt = rng.inRange(-Tokens.Orbit.tilt, Tokens.Orbit.tilt)

            let jitter = rng.inRange(-Tokens.Orbit.angleJitter, Tokens.Orbit.angleJitter)
            let degrees = -90 + CGFloat(index) * (360 / CGFloat(count)) + jitter
            let radians = Double(degrees) * .pi / 180

            let tilted = rotate(
                CGPoint(x: rx * CGFloat(cos(radians)), y: ry * CGFloat(sin(radians))),
                byDegrees: tilt
            )
            let diameter = Tokens.Planet.diameter
                * (1 - (1 - Tokens.Orbit.scale) * t)
                * contract

            return PlanetPlacement(
                point: CGPoint(x: centre.x + tilted.x, y: centre.y + tilted.y),
                radius: diameter / 2,
                colour: Tokens.Palette.planets[index % Tokens.Palette.planets.count],
                isSpent: index == 1 || index == 4,
                inFront: tilted.y >= 0,
                rx: rx,
                ry: ry,
                tilt: tilt
            )
        }
    }

    static func rotate(_ point: CGPoint, byDegrees degrees: CGFloat) -> CGPoint {
        let r = Double(degrees) * .pi / 180
        return CGPoint(
            x: point.x * CGFloat(cos(r)) - point.y * CGFloat(sin(r)),
            y: point.x * CGFloat(sin(r)) + point.y * CGFloat(cos(r))
        )
    }
}

// MARK: - parts

struct OrbitRing: View {
    let planet: PlanetPlacement?
    let centre: CGPoint

    var body: some View {
        if let planet {
            Ellipse()
                .strokeBorder(Tokens.Palette.textFaint.opacity(0.16), lineWidth: 1)
                .frame(width: planet.rx * 2, height: planet.ry * 2)
                .rotationEffect(.degrees(Double(planet.tilt)))
                .position(centre)
        }
    }
}

struct StarField: View {
    let size: CGSize

    var body: some View {
        Canvas { context, canvasSize in
            var rng = Seeded(seed: 402_874)
            for _ in 0..<Tokens.Sky.stars {
                let x = rng.inRange(0, canvasSize.width)
                let y = rng.inRange(0, canvasSize.height)
                let radius = rng.inRange(0.5, 1.4)
                let alpha = rng.inRange(0.06, 0.34)
                let rect = CGRect(x: x, y: y, width: radius * 2, height: radius * 2)
                context.fill(
                    Path(ellipseIn: rect),
                    with: .color(Tokens.Palette.text.opacity(alpha))
                )
            }
        }
        .frame(width: size.width, height: size.height)
        .allowsHitTesting(false)
    }
}

struct PlanetBody: View {
    let radius: CGFloat
    let colour: Color
    let isSpent: Bool

    var body: some View {
        Circle()
            .fill(
                RadialGradient(
                    gradient: Gradient(colors: [colour, colour.opacity(0.55)]),
                    center: UnitPoint(x: 0.34, y: 0.30),
                    startRadius: radius * 0.1,
                    endRadius: radius
                )
            )
            .frame(width: radius * 2, height: radius * 2)
            .spent(isSpent)
    }
}

/// **The sun is the user's icon, not a star** (D-119, PLAN.md §V). It is drawn in the colourway
/// they picked — the same `PlanetBody` treatment every planet gets, at `Sun.diameter` — so the
/// thing at the centre of the System is *them*, and the burst it gives off is their colour. There
/// is deliberately no amber here: a literal sun would say the app has a sky, and it does not.
///
/// Its glow is a shape, not a shadow: a Core Animation shadow would be a placeholder in an
/// ImageRenderer capture (PLANNING.md §1.2).
struct SunBody: View {
    var colour: Color = Tokens.Palette.planet1
    var diameter: CGFloat = Tokens.Sun.diameter

    var body: some View {
        ZStack {
            SunGlow(colour: colour, diameter: diameter)

            PlanetBody(radius: diameter / 2, colour: colour, isSpent: false)
                .overlay(
                    Circle()
                        .fill(
                            RadialGradient(
                                gradient: Gradient(colors: [.white.opacity(0.18), .clear]),
                                center: Tokens.Sun.highlight,
                                startRadius: diameter * 0.02,
                                endRadius: diameter * 0.34
                            )
                        )
                )
                .frame(width: diameter, height: diameter)
        }
    }
}

/// A dub in flight: the arc starts off the planet's edge and stops short of the sun, so it reads
/// as travelling between them rather than through them.
struct FlightArc: View {
    let from: CGPoint
    let to: CGPoint
    var radius: CGFloat = 20

    private let progress: CGFloat = 0.55

    private var control: CGPoint {
        CGPoint(x: (from.x + to.x) / 2 + 48, y: (from.y + to.y) / 2 - 64)
    }

    private var start: CGPoint { offset(from, toward: control, by: radius + 6) }
    private var end: CGPoint { offset(to, toward: control, by: Tokens.Sun.diameter / 2 + 10) }

    private var head: CGPoint {
        let t = progress, one = 1 - t
        return CGPoint(
            x: one * one * start.x + 2 * one * t * control.x + t * t * end.x,
            y: one * one * start.y + 2 * one * t * control.y + t * t * end.y
        )
    }

    var body: some View {
        ZStack {
            arc(trimmed: false)
                .stroke(
                    Tokens.Palette.textFaint.opacity(0.18),
                    style: StrokeStyle(lineWidth: Tokens.Arc.width, lineCap: .round)
                )
            arc(trimmed: true)
                .stroke(
                    Tokens.Palette.planet1.opacity(0.9),
                    style: StrokeStyle(lineWidth: Tokens.Arc.width, lineCap: .round)
                )
            Circle()
                .fill(Tokens.Palette.text)
                .frame(width: 12, height: 12)
                .position(head)
        }
    }

    private func arc(trimmed: Bool) -> Path {
        var path = Path()
        path.move(to: start)
        path.addQuadCurve(to: end, control: control)
        return trimmed ? path.trimmedPath(from: 0, to: progress) : path
    }

    private func offset(_ point: CGPoint, toward target: CGPoint, by distance: CGFloat) -> CGPoint {
        let dx = target.x - point.x, dy = target.y - point.y
        let length = max(0.001, CGFloat((Double(dx * dx + dy * dy)).squareRoot()))
        return CGPoint(x: point.x + dx / length * distance, y: point.y + dy / length * distance)
    }
}

/// Five tabs; hidden until onboarding ends (DESCRIPTION Part 1). The glyphs are SF Symbols
/// **placeholders** — the lexicon is S14's, and nothing here is a decision.
struct TabBar: View {
    private let glyphs = ["calendar", "list.bullet", "sun.max", "bag", "person"]

    var body: some View {
        HStack(spacing: 0) {
            ForEach(Array(glyphs.enumerated()), id: \.offset) { entry in
                Image(systemName: entry.element)
                    .font(.system(size: Tokens.Chrome.tabGlyph, weight: .regular))
                    .foregroundStyle(
                        entry.offset == 2 ? Tokens.Palette.text : Tokens.Palette.textFaint
                    )
                    .frame(maxWidth: .infinity)
            }
        }
        .frame(height: Tokens.Chrome.tabBarHeight, alignment: .top)
        .padding(.top, 12)
        .background(Tokens.Palette.base.opacity(0.92))
    }
}
