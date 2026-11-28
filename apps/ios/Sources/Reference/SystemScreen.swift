import SwiftUI

/// The System, as a reference screen.
///
/// Two things are true of this file and must stay true. It is the **one** screen the phase
/// allows to exist as real code (D-23, narrowed by D-104), and it is a **first pass**: it
/// exists so type, colour and feel can be judged at real values on a real device render, not
/// so its layout can be argued about in the abstract (D-109). Its content is provisional until
/// N-01 says what the System actually holds (FLOWS.md §2).
enum SystemVariant: String, CaseIterable, Sendable {
    /// Nothing thrown yet: the sun, the sky, no orbits.
    case empty
    /// Six planets in the field.
    case six
    /// Six planets, and a throw in flight along the arc.
    case arcMidFlight
}

/// One 402 × 874 pt screen — iPhone 17's logical size, which is also App Store's 1206 × 2622
/// at scale 3 (research/SHIPPING.md §3).
struct SystemScreen: View {
    var variant: SystemVariant
    var canvas: CGSize = CGSize(width: 402, height: 874)

    private var planetCount: Int {
        switch variant {
        case .empty: 0
        case .six, .arcMidFlight: 6
        }
    }

    private var centre: CGPoint {
        CGPoint(x: canvas.width / 2, y: canvas.height * 0.52)
    }

    var body: some View {
        let field = PlanetField.placements(count: planetCount, centre: centre)

        ZStack {
            Tokens.Palette.base
            StarField(size: canvas)
            OrbitField(placements: field, centre: centre)

            ForEach(Array(field.enumerated()), id: \.offset) { entry in
                PlanetBody(
                    radius: entry.element.radius,
                    colour: entry.element.colour,
                    isSpent: entry.element.isSpent
                )
                .position(entry.element.point)
            }

            SunBody().position(centre)

            if variant == .arcMidFlight, let target = field.first {
                FlightArc(from: target.point, to: centre)
            }

            counter
        }
        .frame(width: canvas.width, height: canvas.height)
        .clipped()
    }

    private var counter: some View {
        VStack(alignment: .leading, spacing: 0) {
            Text("1,284")
                .typeStyle(Tokens.TypeScale.counter, weight: Tokens.TypeScale.Weight.semibold)
            Text("2×")
                .typeStyle(
                    Tokens.TypeScale.counter.scaled(0.62),
                    weight: Tokens.TypeScale.Weight.medium,
                    color: Tokens.Palette.textMuted
                )
            Spacer(minLength: 0)
            Text("6")
                .typeStyle(
                    Tokens.TypeScale.label,
                    weight: Tokens.TypeScale.Weight.medium,
                    color: Tokens.Palette.textFaint
                )
        }
        .padding(.horizontal, Tokens.Chrome.gutter)
        .padding(.top, Tokens.Chrome.topAir)
        .padding(.bottom, Tokens.Chrome.bottomAir)
        .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)
    }
}

// MARK: - the field

struct PlanetPlacement: Sendable {
    let point: CGPoint
    let radius: CGFloat
    let colour: Color
    let isSpent: Bool
}

enum PlanetField {
    /// Evenly spread, with a seeded jitter so the field is not a clock face. `orbit.angle` is
    /// still open (S3, Q-11); this is the render's stand-in, named here rather than pretended to
    /// be decided.
    static func placements(count: Int, centre: CGPoint) -> [PlanetPlacement] {
        guard count > 0 else { return [] }
        var rng = Seeded(seed: 20_261_127)

        return (0..<count).map { index in
            let t = count == 1 ? 0 : CGFloat(index) / CGFloat(count - 1)
            let orbit = Tokens.Orbit.radiusInner
                + (Tokens.Orbit.radiusOuter - Tokens.Orbit.radiusInner) * t
            let jitter = rng.inRange(-Tokens.Orbit.angleJitter, Tokens.Orbit.angleJitter)
            let degrees = -90 + CGFloat(index) * (360 / CGFloat(count)) + jitter
            let radians = Double(degrees) * .pi / 180

            let diameter = Tokens.Planet.diameter
                * (1 - (1 - Tokens.Orbit.scale) * t)

            return PlanetPlacement(
                point: CGPoint(
                    x: centre.x + orbit * CGFloat(cos(radians)),
                    y: centre.y + orbit * CGFloat(sin(radians))
                ),
                radius: diameter / 2,
                colour: Tokens.Palette.planets[index % Tokens.Palette.planets.count],
                // Two spent planets, so the dim is judged in place rather than on a chip.
                isSpent: index == 1 || index == 4
            )
        }
    }
}

// MARK: - parts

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

struct OrbitField: View {
    let placements: [PlanetPlacement]
    let centre: CGPoint

    var body: some View {
        ForEach(Array(placements.enumerated()), id: \.offset) { entry in
            let dx = Double(entry.element.point.x - centre.x)
            let dy = Double(entry.element.point.y - centre.y)
            let orbit = CGFloat((dx * dx + dy * dy).squareRoot())
            Circle()
                .strokeBorder(Tokens.Palette.textFaint.opacity(0.16), lineWidth: 1)
                .frame(width: orbit * 2, height: orbit * 2)
                .position(centre)
        }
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

struct SunBody: View {
    var body: some View {
        ZStack {
            // The glow is a shape, not a shadow: a Core Animation shadow would be a
            // placeholder in an ImageRenderer capture (PLANNING.md §1.2).
            Circle()
                .fill(
                    RadialGradient(
                        gradient: Gradient(colors: [
                            Tokens.Sun.limb.opacity(0.24),
                            Tokens.Sun.limb.opacity(0),
                        ]),
                        center: .center,
                        startRadius: Tokens.Sun.diameter * 0.5,
                        endRadius: Tokens.Sun.diameter * 1.9
                    )
                )
                .frame(width: Tokens.Sun.diameter * 3.8, height: Tokens.Sun.diameter * 3.8)

            Circle()
                .fill(
                    RadialGradient(
                        gradient: Gradient(colors: [Tokens.Sun.core, Tokens.Sun.limb]),
                        center: Tokens.Sun.highlight,
                        startRadius: Tokens.Sun.diameter * 0.05,
                        endRadius: Tokens.Sun.diameter * 0.5
                    )
                )
                .frame(width: Tokens.Sun.diameter, height: Tokens.Sun.diameter)
        }
    }
}

struct FlightArc: View {
    let from: CGPoint
    let to: CGPoint

    /// Where the dub has got to: the stall point is Q-13 and open, so this is the render's
    /// stand-in — the arc shows its travelled portion and a head.
    private let progress: CGFloat = 0.55

    private var control: CGPoint {
        CGPoint(x: (from.x + to.x) / 2 + 60, y: (from.y + to.y) / 2 - 70)
    }

    private var head: CGPoint {
        let t = progress
        let one = 1 - t
        return CGPoint(
            x: one * one * from.x + 2 * one * t * control.x + t * t * to.x,
            y: one * one * from.y + 2 * one * t * control.y + t * t * to.y
        )
    }

    var body: some View {
        ZStack {
            arc(trimmed: false)
                .stroke(
                    Tokens.Palette.textFaint.opacity(0.22),
                    style: StrokeStyle(lineWidth: Tokens.Arc.width, lineCap: .round)
                )
            arc(trimmed: true)
                .stroke(
                    Tokens.Palette.planet1.opacity(0.85),
                    style: StrokeStyle(lineWidth: Tokens.Arc.width, lineCap: .round)
                )
            Circle()
                .fill(Tokens.Palette.text)
                .frame(width: 10, height: 10)
                .position(head)
        }
    }

    private func arc(trimmed: Bool) -> Path {
        var path = Path()
        path.move(to: from)
        path.addQuadCurve(to: to, control: control)
        return trimmed ? path.trimmedPath(from: 0, to: progress) : path
    }
}
