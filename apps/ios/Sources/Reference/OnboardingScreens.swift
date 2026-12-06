import SwiftUI

/// Onboarding, as the founder described it (DESCRIPTION.md Part 1), rendered on the System
/// composition with the tab bar hidden (D-101).
///
/// Every word in this file is the founder's, verbatim — including `Lets` without an apostrophe
/// and the stray `j` — because `DESCRIPTION.md` is source and the copy belongs to them (D-39,
/// D-107). Nothing here is animated: each case is one beat's **arrived** state, which is what a
/// still render can honestly show (D-113, Tier A).
///
/// The beats are `S0`…`S8` in the description; the ones written `S3b`, `S5b`, `S6b` are states the
/// description puts inside a single screen and that a founder judges separately.
enum OnboardingBeat: String, CaseIterable, Sendable {
    case launch        // S0 — the wordmark
    case premise       // S1 — the three lines
    case star          // S2 — five colourways
    case dubFirst      // S3 — first swipe up
    case dubSecond     // S3 — second line appears, the diamond has risen
    case dubThrown     // S3 — the counter says 1
    case plans         // S4 — `new plan`
    case sheet         // S5 — the form, opened by demonstration
    case sheetSkipped  // S5b — blurred, `skip em for now`
    case planetBorn    // S6 — the blue region becomes a planet
    case arc           // S6b — the `me` / `Test` arc under the hold
    case close         // S7 — `good luck.`
    case open          // S8 — the bar appears
}

struct OnboardingScreen: View {
    var beat: OnboardingBeat
    var canvas: CGSize = CGSize(width: Layout.width, height: Layout.height)
    /// The colourway picked in S2; the default blue until the founder says otherwise.
    private let chosen = Tokens.Palette.planet1

    var body: some View {
        ZStack {
            Tokens.Palette.base
            scene
            content
        }
        .frame(width: canvas.width, height: canvas.height)
        .clipped()
    }

    // MARK: - what is behind the copy

    @ViewBuilder
    private var scene: some View {
        switch beat {
        case .launch, .premise:
            EmptyView()

        case .star:
            StarField(size: canvas).opacity(0.5)

        case .dubFirst, .dubSecond, .dubThrown, .plans:
            // "Very faint stars fade into the background" (S3). The sun is the user's own icon
            // (D-119). S3 and S3b hold it a step higher (`s3.sun`) than the screens that follow,
            // which keep `sun.alone`; neither is in the upper third it takes once the orbits
            // are around it.
            StarField(size: canvas).opacity(0.55)
            Avatar(colour: chosen, diameter: Tokens.Chrome.avatarDiameter * 1.35)
                .position(
                    (beat == .dubFirst || beat == .dubSecond ? Layout.s3_sun : Layout.sun_alone).point(
                        size: CGSize(
                            width: Tokens.Chrome.avatarDiameter * 1.35,
                            height: Tokens.Chrome.avatarDiameter * 1.35
                        )
                    )
                )
            if beat != .dubFirst {
                counter(shownAt: canvas.width - Tokens.Chrome.gutter)
            }

        case .sheet, .sheetSkipped:
            StarField(size: canvas).opacity(0.4)
            sheet

        case .planetBorn, .arc:
            StarField(size: canvas).opacity(0.5)
            SystemScreen(variant: .empty, canvas: canvas, showsChrome: false, sunColour: chosen)
                .overlay(alignment: .topLeading) {
                    PlanetBody(radius: 22, colour: chosen, isSpent: false)
                        .position(x: 300, y: 330)
                }
            if beat == .arc { arcPicker }

        case .close:
            SystemScreen(variant: .six, canvas: canvas, showsChrome: false, sunColour: chosen)
                .blur(radius: 14)

        case .open:
            SystemScreen(variant: .six, canvas: canvas, showsChrome: true, sunColour: chosen)
        }
    }

    /// S2's five colourways with the chosen one ringed. Placed by the case, not stacked.
    private var colourways: some View {
        HStack(spacing: 18) {
            ForEach(Array(Tokens.Palette.planets.enumerated()), id: \.offset) { entry in
                Avatar(colour: entry.element, diameter: Tokens.Chrome.avatarDiameter)
                    .overlay(
                        Circle()
                            .strokeBorder(
                                entry.offset == 0 ? Tokens.Palette.text.opacity(0.9) : .clear,
                                lineWidth: 2
                            )
                            .frame(
                                width: Tokens.Chrome.avatarDiameter + 12,
                                height: Tokens.Chrome.avatarDiameter + 12
                            )
                    )
            }
        }
    }

    private func counter(shownAt x: CGFloat) -> some View {
        HStack(alignment: .firstTextBaseline, spacing: 8) {
            Text("🌠").typeStyle(Tokens.TypeScale.statement)
            Text("1").typeStyle(Tokens.TypeScale.statement, weight: Tokens.TypeScale.Weight.semibold)
        }
        .padding(.horizontal, Tokens.Chrome.gutter)
        .padding(.top, Tokens.Chrome.topAir)
        .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topTrailing)
    }

    // MARK: - the copy

    @ViewBuilder
    private var content: some View {
        switch beat {
        case .launch:
            // "planetc." — the founder's period — centred on the screen's middle, on the line
            // `design/layout.json` calls `wordmark` (D-126).
            ZStack(alignment: .topLeading) {
                OnGrid(
                    text: Copy.c001,
                    step: Tokens.TypeScale.wordmark,
                    weight: Tokens.TypeScale.Weight.semibold,
                    element: Layout.wordmark,
                    canvasWidth: canvas.width
                )
            }
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)

        case .premise:
            // S1: three phrases on `left.line1…3`, `continue` on `continue` — all named in
            // `design/layout.json`, none of them numbered here.
            ZStack(alignment: .topLeading) {
                OnGrid(text: Copy.c002, element: Layout.left_line1, canvasWidth: canvas.width)
                OnGrid(
                    text: Copy.c003,
                    element: Layout.left_line2,
                    canvasWidth: canvas.width
                )
                OnGrid(text: Copy.c004, element: Layout.left_line3, canvasWidth: canvas.width)
                Placed(
                    element: Layout.continueButton,
                    baseline: Tokens.TypeScale.statement.firstBaseline,
                    canvasWidth: canvas.width
                ) { alignment in continueAffordance.multilineTextAlignment(alignment) }
            }
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)

        case .star:
            // S2: the first two lines are S1's, on the same rows; the third is S2's own
            // (`s2.line3`, 20 pt above S1's third line) and the swatches follow it on
            // `left.swatches`. Placed, not stacked, so nothing above moves.
            ZStack(alignment: .topLeading) {
                OnGrid(text: Copy.c006, element: Layout.left_line1, canvasWidth: canvas.width)
                OnGrid(text: Copy.c007, element: Layout.left_line2, canvasWidth: canvas.width)
                OnGrid(text: Copy.c008, element: Layout.s2_line3, canvasWidth: canvas.width)
                colourways
                    .offset(
                        x: Layout.left_swatches.box(width: canvas.width).x,
                        y: Layout.left_swatches.top(inside: 0)
                    )
                Placed(
                    element: Layout.continueButton,
                    baseline: Tokens.TypeScale.statement.firstBaseline,
                    canvasWidth: canvas.width
                ) { alignment in continueAffordance.multilineTextAlignment(alignment) }
            }
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)

        case .dubFirst, .dubSecond:
            // Above the sun: `s3.line1` centred on the screen's middle, and — when the beat adds
            // it — `right.line2` below it, so the second line appears *under* the first rather
            // than pushing it down.
            ZStack(alignment: .topLeading) {
                Placed(
                    element: Layout.s3_line1,
                    baseline: Tokens.TypeScale.statement.firstBaseline,
                    canvasWidth: canvas.width
                ) { alignment in
                    Text(Copy.c009)
                        .typeStyle(Tokens.TypeScale.statement)
                        .multilineTextAlignment(alignment)
                        .fixedSize(horizontal: false, vertical: true)
                }

                if beat == .dubSecond {
                    Placed(
                        element: Layout.right_line2,
                        baseline: Tokens.TypeScale.statement.firstBaseline,
                        canvasWidth: canvas.width
                    ) { alignment in
                        Text(Copy.c010)
                            .typeStyle(Tokens.TypeScale.statement, color: Tokens.Palette.textMuted)
                            .multilineTextAlignment(alignment)
                            .fixedSize(horizontal: false, vertical: true)
                    }
                }

                // The dub itself: horizontal middle, low on the bottom, still below the sun it is
                // aimed at. S3 does not show it — it arrives with the second swipe (6 Dec) — and
                // on S3b it sits 0.14 of the height higher than it will rest.
                if beat == .dubSecond {
                    Diamond()
                        .offset(y: -canvas.height * 0.14)
                        .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .bottom)
                        .padding(.bottom, Tokens.Chrome.topAir)
                }
            }
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)

        case .dubThrown:
            // The counter says 1. This `continue` has its own row: S1 and S2's moved down a unit
            // on 6 Dec and this one did not.
            ZStack(alignment: .topLeading) {
                Placed(
                    element: Layout.continueButton_thrown,
                    baseline: Tokens.TypeScale.statement.firstBaseline,
                    canvasWidth: canvas.width
                ) { alignment in continueAffordance.multilineTextAlignment(alignment) }
            }
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)

        case .plans:
            // S4 repeats the rhythm: the sentence on `right.line1`, the pill on `plan.pill` — both
            // above the sun, which is `sun.alone`.
            ZStack(alignment: .topLeading) {
                Placed(
                    element: Layout.right_line1,
                    baseline: Tokens.TypeScale.statement.firstBaseline,
                    canvasWidth: canvas.width
                ) { alignment in
                    Text(Copy.c011)
                        .typeStyle(Tokens.TypeScale.statement)
                        .multilineTextAlignment(alignment)
                        .fixedSize(horizontal: false, vertical: true)
                }
                Placed(
                    element: Layout.plan_pill,
                    baseline: Tokens.Chrome.pillPadY + Tokens.TypeScale.body.firstBaseline,
                    canvasWidth: canvas.width
                ) { alignment in newPlanButton.multilineTextAlignment(alignment) }
            }
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)

        case .sheet, .sheetSkipped:
            VStack(alignment: .leading, spacing: 0) {
                Text(
                    beat == .sheet
                        ? Copy.c013
                        : Copy.c014
                )
                .typeStyle(Tokens.TypeScale.body, weight: Tokens.TypeScale.Weight.regular, color: Tokens.Palette.textMuted)
                .padding(.horizontal, Tokens.Chrome.gutter)
                .padding(.top, Layout.plan_sheet.top(inside: 0))
                Spacer(minLength: 0)
            }
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)

        case .planetBorn:
            VStack(alignment: .trailing, spacing: 0) {
                Spacer(minLength: 0)
                Text(Copy.c016)
                    .typeStyle(Tokens.TypeScale.statement, weight: Tokens.TypeScale.Weight.regular)
                Spacer(minLength: 0)
            }
            .padding(.horizontal, Tokens.Chrome.gutter)
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .trailing)

        case .arc:
            VStack(alignment: .trailing, spacing: 14) {
                Spacer(minLength: 0)
                Text(Copy.c017)
                    .typeStyle(Tokens.TypeScale.body, weight: Tokens.TypeScale.Weight.regular)
                    .multilineTextAlignment(.trailing)
                Diamond()
                    .padding(.trailing, 60)
            }
            .padding(.horizontal, Tokens.Chrome.gutter)
            .padding(.bottom, Tokens.Chrome.topAir)
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .bottomTrailing)

        case .close:
            Text(Copy.c020)
                .typeStyle(Tokens.TypeScale.statement, weight: Tokens.TypeScale.Weight.regular)
                .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .center)

        case .open:
            EmptyView()
        }
    }

    private var newPlanButton: some View {
        Text(Copy.c012)
            .typeStyle(Tokens.TypeScale.body, weight: Tokens.TypeScale.Weight.medium, color: Tokens.Palette.base)
            .padding(.horizontal, Tokens.Chrome.pillPadX)
            .padding(.vertical, Tokens.Chrome.pillPadY)
            .background(
                RoundedRectangle(cornerRadius: Tokens.Chrome.pillRadius, style: .continuous)
                    .fill(Tokens.Palette.accent)
            )
    }

    /// The `continue` button: a capsule 44 pt tall and fully rounded, **outline only** — no fill,
    /// a 1 pt stroke, both it and the label in the muted accent (founder, 6 Dec) — the label at the
    /// statement size in regular weight, with the arrow the same size as the word. Its right edge sits on the x = 9 line (360 pt), so the
    /// element's anchor is `right: 360`, not the old cell 9.5.
    private var continueAffordance: some View {
        HStack(spacing: 8) {
            Text(Copy.c005)
                .typeStyle(
                    Tokens.TypeScale.statement,
                    weight: Tokens.TypeScale.Weight.regular,
                    color: Tokens.Palette.accentMuted
                )
            Image(systemName: "arrow.right")
                .font(.system(size: Tokens.TypeScale.statement.size, weight: .regular))
                .foregroundStyle(Tokens.Palette.accentMuted)
        }
        .padding(.horizontal, Tokens.Chrome.button.padX)
        .frame(height: Tokens.Chrome.button.height)
        .background(
            Capsule().strokeBorder(Tokens.Palette.accentMuted, lineWidth: Tokens.Chrome.button.stroke)
        )
    }

    // MARK: - the plan sheet, and the hold arc

    /// S5: a blue region that covers most of the screen, its top edge a minimal angled arc like a
    /// horizon line, filled with the seven fields the description names.
    private var sheet: some View {
        // The frame's top edge is `plan.sheet` in the manifest (D-129); its height is still a
        // fraction of the canvas, because the sheet's interior is a stack rather than positions.
        VStack(spacing: 0) {
            Spacer(minLength: 0)
            ZStack(alignment: .top) {
                HorizonShape()
                    .fill(Tokens.Palette.planet1)
                    .frame(height: canvas.height * 0.75)
                    .overlay(alignment: .top) {
                        VStack(spacing: 0) {
                            placeholderField(Copy.c021)
                            placeholderField(Copy.c022)
                            placeholderField(Copy.c023)
                            toggleField(Copy.c024)
                            toggleField(Copy.c025 + "  ·  " + Copy.c026)
                            toggleField(Copy.c027)
                            toggleField(Copy.c028)
                            Spacer(minLength: 0)
                        }
                        .padding(.horizontal, Tokens.Chrome.gutter)
                        .padding(.top, canvas.height * 0.075)
                        .blur(radius: beat == .sheetSkipped ? 7 : 0)
                        .overlay {
                            if beat == .sheetSkipped {
                                Tokens.Palette.planet1.opacity(0.35)
                            }
                        }
                    }
                    .overlay(alignment: .top) {
                        if beat == .sheetSkipped {
                            Text(Copy.c015)
                                .typeStyle(
                                    Tokens.TypeScale.counter,
                                    weight: Tokens.TypeScale.Weight.semibold,
                                    color: Tokens.Palette.base.opacity(0.85)
                                )
                                .padding(.top, canvas.height * 0.16)
                        }
                    }
            }
        }
        .ignoresSafeArea()
    }

    private func placeholderField(_ label: String) -> some View {
        HStack {
            Text(label)
                .typeStyle(Tokens.TypeScale.body, color: Tokens.Palette.base.opacity(0.75))
            Spacer(minLength: 0)
        }
        .padding(.vertical, 13)
        .overlay(alignment: .bottom) {
            Rectangle()
                .fill(Tokens.Palette.base.opacity(0.22))
                .frame(height: 1)
        }
    }

    private func toggleField(_ label: String) -> some View {
        HStack {
            Text(label)
                .typeStyle(Tokens.TypeScale.body, color: Tokens.Palette.base.opacity(0.75))
            Spacer(minLength: 0)
            Capsule()
                .fill(Tokens.Palette.base.opacity(0.25))
                .frame(width: 34, height: 20)
        }
        .padding(.vertical, 11)
    }

    /// S6b: the semicircular arc, split into `me` and `Test`, above the held diamond.
    private var arcPicker: some View {
        VStack {
            Spacer(minLength: 0)
            ZStack {
                Circle()
                    .trim(from: 0.5, to: 1.0)
                    .stroke(
                        Tokens.Palette.textFaint.opacity(0.35),
                        style: StrokeStyle(lineWidth: Tokens.Arc.width, lineCap: .butt)
                    )
                    .frame(width: Tokens.Arc.radius * 2, height: Tokens.Arc.radius * 2)

                Circle()
                    .trim(from: 0.5, to: 0.75)
                    .stroke(
                        Tokens.Palette.text.opacity(0.16),
                        style: StrokeStyle(lineWidth: Tokens.Arc.width, lineCap: .butt)
                    )
                    .frame(width: Tokens.Arc.radius * 2, height: Tokens.Arc.radius * 2)

                Avatar(colour: chosen, diameter: 26)
                    .offset(y: -Tokens.Arc.radius)
                    .overlay {
                        Text(Copy.c018)
                            .typeStyle(Tokens.TypeScale.body, color: Tokens.Palette.textMuted)
                            .offset(y: -Tokens.Arc.radius - 24)
                    }

                PlanetBody(radius: 13, colour: chosen, isSpent: false)
                    .offset(x: Tokens.Arc.radius, y: 0)
                    .overlay {
                        Text(Copy.c019)
                            .typeStyle(Tokens.TypeScale.body, color: Tokens.Palette.textMuted)
                            .offset(x: Tokens.Arc.radius + 30)
                    }
            }
            .frame(height: Tokens.Arc.radius + 40)
            .padding(.bottom, 8)
        }
        .padding(.bottom, canvas.height * 0.26)
    }
}

// MARK: - parts the description invents

/// A "very light / baby blue" region whose top edge is "a very minimal angled arc — like a
/// horizon line" (DESCRIPTION Part 1, S5).
struct HorizonShape: Shape {
    func path(in rect: CGRect) -> Path {
        var path = Path()
        let rise = rect.width * 0.09
        path.move(to: CGPoint(x: 0, y: rise))
        path.addQuadCurve(
            to: CGPoint(x: rect.width, y: 0),
            control: CGPoint(x: rect.width * 0.5, y: -rise * 0.15)
        )
        path.addLine(to: CGPoint(x: rect.width, y: rect.height))
        path.addLine(to: CGPoint(x: 0, y: rect.height))
        path.closeSubpath()
        return path
    }
}

/// The user's avatar: "a relatively dark base colour, with brightly coloured streaks going in and
/// out of the circle and little pops of colour" (DESCRIPTION Part 1, S2). Icon design is deferred;
/// this is the intent, drawn at the only size we have.
struct Avatar: View {
    let colour: Color
    var diameter: CGFloat = 56

    var body: some View {
        ZStack {
            Circle()
                .fill(
                    RadialGradient(
                        gradient: Gradient(colors: [colour.opacity(0.85), colour.opacity(0.35)]),
                        center: UnitPoint(x: 0.35, y: 0.3),
                        startRadius: 1,
                        endRadius: diameter * 0.5
                    )
                )
            Circle()
                .trim(from: 0.08, to: 0.32)
                .stroke(Tokens.Palette.text.opacity(0.5), style: StrokeStyle(lineWidth: 1.5, lineCap: .round))
                .padding(diameter * 0.16)
                .rotationEffect(.degrees(24))
            Circle()
                .trim(from: 0.55, to: 0.82)
                .stroke(Tokens.Palette.text.opacity(0.28), style: StrokeStyle(lineWidth: 1.5, lineCap: .round))
                .padding(diameter * 0.10)
                .rotationEffect(.degrees(-38))
            Circle()
                .fill(Tokens.Palette.text.opacity(0.75))
                .frame(width: diameter * 0.09, height: diameter * 0.09)
                .offset(x: diameter * 0.22, y: -diameter * 0.18)
            Circle()
                .fill(Tokens.Palette.accent.opacity(0.8))
                .frame(width: diameter * 0.06, height: diameter * 0.06)
                .offset(x: -diameter * 0.24, y: diameter * 0.20)
        }
        .frame(width: diameter, height: diameter)
    }
}

/// "A diamond with a `W` on it" (DESCRIPTION Part 1, S3) — the dub itself.
/// The dub, as it appears in the hand and in flight: a **wide** lozenge, 200 × 120 pt, with the
/// `W` upright inside it. Not a rotated square — a square turned 45° is always as tall as it is
/// wide, and the founder's dub is wider than it is tall (D-120).
struct Diamond: View {
    var width: CGFloat = Tokens.Dub.width
    var height: CGFloat = Tokens.Dub.height

    var body: some View {
        Lozenge()
            .fill(
                LinearGradient(
                    colors: [Tokens.Palette.text, Tokens.Palette.textMuted],
                    startPoint: .topLeading,
                    endPoint: .bottomTrailing
                )
            )
            .frame(width: width, height: height)
            .overlay {
                Text("W")
                    .font(.system(size: height * 0.34, weight: .semibold))
                    .foregroundStyle(Tokens.Palette.base)
            }
    }
}

/// A rhombus with rounded corners, sized to whatever frame it is given — so 200 × 120 is a
/// lozenge and 58 × 58 would be the old rotated square. The corners are cut back by `rounding`
/// along each edge and joined with a quad curve through the vertex.
struct Lozenge: Shape {
    var rounding: CGFloat = 0.22

    func path(in rect: CGRect) -> Path {
        let points = [
            CGPoint(x: rect.midX, y: rect.minY),
            CGPoint(x: rect.maxX, y: rect.midY),
            CGPoint(x: rect.midX, y: rect.maxY),
            CGPoint(x: rect.minX, y: rect.midY),
        ]
        let cut = min(rect.width, rect.height) * rounding
        var path = Path()

        for index in 0..<4 {
            let previous = points[(index + 3) % 4]
            let corner = points[index]
            let next = points[(index + 1) % 4]

            let incoming = shortened(corner, toward: previous, by: cut)
            let outgoing = shortened(corner, toward: next, by: cut)

            if index == 0 { path.move(to: incoming) } else { path.addLine(to: incoming) }
            path.addQuadCurve(to: outgoing, control: corner)
        }

        path.closeSubpath()

        // Rounded corners pull the extremes inward — a quad curve reaching a corner only gets
        // three quarters of the way there — so the shape is normalised onto its own bounding box.
        // Without this a 200 × 120 frame draws 177 × 106, which is measurably not what was asked
        // for (D-120).
        let box = path.boundingRect
        guard box.width > 0, box.height > 0 else { return path }
        let normalise = CGAffineTransform(translationX: -box.minX, y: -box.minY)
            .concatenating(
                CGAffineTransform(
                    scaleX: rect.width / box.width,
                    y: rect.height / box.height
                )
            )
        return path.applying(normalise)
    }

    private func shortened(_ point: CGPoint, toward target: CGPoint, by distance: CGFloat) -> CGPoint {
        let dx = target.x - point.x, dy = target.y - point.y
        let length = max(0.001, CGFloat((Double(dx * dx + dy * dy)).squareRoot()))
        return CGPoint(x: point.x + dx / length * distance, y: point.y + dy / length * distance)
    }
}
