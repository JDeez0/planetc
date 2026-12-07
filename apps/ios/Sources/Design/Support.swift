import SwiftUI
import UIKit

extension Color {
    /// `0xRRGGBB` — the form the tokens are written in.
    init(hex: UInt32) {
        self.init(
            .sRGB,
            red: Double((hex >> 16) & 0xFF) / 255,
            green: Double((hex >> 8) & 0xFF) / 255,
            blue: Double(hex & 0xFF) / 255,
            opacity: 1
        )
    }
}

extension Tokens.TypeScale.Step {
    /// SF Pro at this step. Tabular figures everywhere, because every number in the app is
    /// compared against another number (tokens.md, `type.numerals`).
    func font(_ weight: Font.Weight = Tokens.TypeScale.Weight.regular) -> Font {
        Font.system(size: size, weight: weight).monospacedDigit()
    }

    /// A size step's line-height multiplier expressed as the extra points SwiftUI wants.
    ///
    /// SwiftUI adds `lineSpacing` to the font's *own* line height, not to the type size — SF Pro
    /// at 22 pt already sets 26.4 pt — so the subtraction is against `UIFont.lineHeight`. Measured
    /// on the 28 Nov render: with `(lineHeight - 1) * size`, a wrapped paragraph's second baseline
    /// fell 32.4 pt below the first, not the 28 pt the grid names (D-118).
    var extraLineSpacing: CGFloat {
        max(0, lineHeight * size - UIFont.systemFont(ofSize: size).lineHeight)
    }

    /// Cap height — the top of a capital or a digit. The badge is centred on the number's optical
    /// middle, which is half of this above its baseline (D-143).
    var capHeight: CGFloat { UIFont.systemFont(ofSize: size).capHeight }

    /// The distance from the top of the type's line box to its first baseline. Placing *this*,
    /// not the box's top, is what puts a baseline on a grid line (D-118).
    var firstBaseline: CGFloat { UIFont.systemFont(ofSize: size).ascender }

    /// A step at another size, keeping its rhythm — the counter's multiplier line is this.
    func scaled(_ factor: CGFloat) -> Self {
        .init(size: size * factor, lineHeight: lineHeight, tracking: tracking * factor)
    }
}

extension Layout.Element {
    /// The box an anchored run occupies, in SwiftUI's top-left space: where the frame starts, how
    /// wide it may run, and which edge the words hang from. Every box keeps the far gutter, so a
    /// long line **wraps inside the margins** instead of running to the screen edge — the width is
    /// what makes `we all spend 30 years…` break in two. A `centre` box is the two gutters, whose
    /// middle is the screen's own middle.
    func box(width canvasWidth: CGFloat) -> (x: CGFloat, width: CGFloat, alignment: Alignment) {
        let gutter = Tokens.Chrome.gutter
        switch x {
        case .left(let v): return (v, max(0, canvasWidth - v - gutter), .leading)
        case .right(let v): return (gutter, max(0, v - gutter), .trailing)
        case .centre: return (gutter, max(0, canvasWidth - 2 * gutter), .center)
        }
    }

    /// The distance from the screen's top edge to the element's top, given what the anchor means
    /// for that kind of thing: a text run's first baseline inside the box, or half a shape's height.
    func top(inside offset: CGFloat) -> CGFloat {
        switch y {
        case .top(let v): return Layout.origin - v
        case .baseline(let v): return Layout.origin - v - offset
        case .centre(let v): return Layout.origin - v - offset
        case .bottom(let v): return Layout.origin - v - offset
        }
    }

    /// The centre point for a shape of this size — what `.position` wants.
    func point(size: CGSize) -> CGPoint {
        let cx: CGFloat
        switch x {
        case .left(let v): cx = v + size.width / 2
        case .centre(let v): cx = v
        case .right(let v): cx = v - size.width / 2
        }
        let cy: CGFloat
        switch y {
        case .top(let v): cy = Layout.origin - v + size.height / 2
        case .centre(let v): cy = Layout.origin - v
        case .bottom(let v): cy = Layout.origin - v - size.height / 2
        case .baseline(let v): cy = Layout.origin - v + size.height / 2
        }
        return CGPoint(x: cx, y: cy)
    }
}

extension Copy {
    /// The register's two pieces of light markup, both rendered: `_word_` becomes an underlined run
    /// and `*word*` an italic one (D-151, D-172). The markers never reach the screen, and
    /// `scripts/paper.py` reads the same convention, so the sheet and the app cannot disagree about
    /// which word is marked.
    static func attributed(_ text: String) -> AttributedString {
        var out = AttributedString()
        var underlined = false
        var italic = false
        var run = ""
        func flush() {
            guard !run.isEmpty else { return }
            var piece = AttributedString(run)
            if underlined { piece.underlineStyle = .single }
            if italic { piece.inlinePresentationIntent = .emphasized }
            out += piece
            run = ""
        }
        for character in text {
            switch character {
            case "_": flush(); underlined.toggle()
            case "*": flush(); italic.toggle()
            default: run.append(character)
            }
        }
        flush()
        return out
    }
}

extension Tokens.TypeScale {
    /// The `continue` button's label: the statement face **one point smaller** (founder, 6 Dec) —
    /// a scaled step rather than a third size in the scale, so D-117's two sizes still hold.
    static var buttonLabel: Step {
        statement.scaled((statement.size - 1) / statement.size)
    }
}

/// A run of copy at a named element of `design/layout.json` (D-127). The element says where it
/// hangs — x, and y measured *up* from the bottom-left of the canvas — and `baseline` is only how
/// far the words' first baseline sits inside their own box. Nothing here invents a spacing: the
/// element is the spacing.
struct Placed<Content: View>: View {
    let element: Layout.Element
    let baseline: CGFloat
    let canvasWidth: CGFloat
    @ViewBuilder let content: (_ alignment: TextAlignment) -> Content

    var body: some View {
        let box = element.box(width: canvasWidth)
        content(box.alignment == .trailing ? .trailing : (box.alignment == .center ? .center : .leading))
            .frame(width: box.width, alignment: box.alignment)
            // Anchor to the screen's top-left before offsetting. `.offset` is measured from wherever
            // the parent put the view, and a parent `ZStack` defaults to centred — which is how the
            // point count ended up 400 pt low while every copy run (inside a top-leading ZStack)
            // looked right. A full-canvas frame makes the element's origin the screen's origin
            // wherever it is used (D-147).
            .frame(width: canvasWidth, height: Layout.height, alignment: .topLeading)
            .offset(x: box.x, y: element.top(inside: baseline))
    }
}

/// **The score** — a grey `W` tile and the number in the point gold, the number on the grid baseline
/// `count` and the tile centred on the number's optical middle, so the `W` rides higher than the digit
/// (D-141, D-143).
///
/// **One element, one definition, every screen** (D-204). It was two: this, on the onboarding beats, and
/// a 64 pt "1,284" with a "2×" under it on the System — a number and a multiplier neither the description
/// nor a decision ever named. The invented one is retired, and every screen that shows a score composes
/// this.
struct ScoreCounter: View {
    var value: String = "1"
    var canvasWidth: CGFloat = Layout.width

    var body: some View {
        Placed(
            element: Layout.count,
            baseline: Tokens.TypeScale.statement.firstBaseline,
            canvasWidth: canvasWidth
        ) { _ in
            HStack(alignment: .firstTextBaseline, spacing: 6) {
                badge
                    .alignmentGuide(.firstTextBaseline) { guide in
                        // the guide is "this point lands on the baseline": put it half a cap-height below
                        // the badge's centre, so the centre lands on the digits' middle
                        guide[VerticalAlignment.center] + Tokens.TypeScale.statement.capHeight / 2
                    }
                Text(value)
                    .typeStyle(
                        Tokens.TypeScale.statement,
                        weight: Tokens.TypeScale.Weight.regular,
                        color: Tokens.Palette.point
                    )
            }
        }
    }

    private var badge: some View {
        RoundedRectangle(cornerRadius: Tokens.Chrome.badgeRadius, style: .continuous)
            .fill(Tokens.Palette.textFaint)
            .frame(width: Tokens.Chrome.badgeSize, height: Tokens.Chrome.badgeSize)
            .overlay {
                Text("W")
                    .font(.system(size: Tokens.Chrome.badgeSize * 0.58, weight: .bold))
                    .foregroundStyle(Tokens.Palette.base)
            }
    }
}

/// One run of copy at a named element — `OnGrid(text: "planetc.", step: ..., at: .wordmark)`.
struct OnGrid: View {
    let text: String
    var step: Tokens.TypeScale.Step = Tokens.TypeScale.statement
    var weight: Font.Weight = Tokens.TypeScale.Weight.regular
    var color: Color = Tokens.Palette.textMuted
    let element: Layout.Element
    let canvasWidth: CGFloat

    var body: some View {
        Placed(element: element, baseline: step.firstBaseline, canvasWidth: canvasWidth) { alignment in
            Text(text)
                .typeStyle(step, weight: weight, color: color)
                .multilineTextAlignment(alignment)
                .fixedSize(horizontal: false, vertical: true)
        }
    }
}

private struct TextStyle: ViewModifier {
    let step: Tokens.TypeScale.Step
    let weight: Font.Weight
    let color: Color

    func body(content: Content) -> some View {
        content
            .font(step.font(weight))
            .tracking(step.tracking)
            .lineSpacing(step.extraLineSpacing)
            .foregroundStyle(color)
    }
}

extension View {
    func typeStyle(
        _ step: Tokens.TypeScale.Step,
        weight: Font.Weight = Tokens.TypeScale.Weight.regular,
        color: Color = Tokens.Palette.text
    ) -> some View {
        modifier(TextStyle(step: step, weight: weight, color: color))
    }

    /// The one spent treatment (D-86, INV-005): `saturate(0.46) brightness(0.72)`.
    /// SwiftUI's `.saturation()` is the first; brightness is a multiply, so it is
    /// `.colorMultiply(Color(white: 0.72))` — the additive `.brightness()` would be wrong.
    func spent(_ isSpent: Bool = true) -> some View {
        saturation(isSpent ? Tokens.Dim.saturation : 1)
            .colorMultiply(Color(white: isSpent ? Tokens.Dim.brightness : 1))
    }
}

/// A fixed generator, so a render is the same picture on every run (PLANNING §3.6, determinism).
struct Seeded {
    private var state: UInt64

    init(seed: UInt64) {
        state = seed
    }

    mutating func unit() -> Double {
        state = state &* 6364136223846793005 &+ 1442695040888963407
        return Double((state >> 33) & 0x7FFF_FFFF) / Double(0x7FFF_FFFF)
    }

    mutating func inRange(_ lower: CGFloat, _ upper: CGFloat) -> CGFloat {
        lower + (upper - lower) * CGFloat(unit())
    }
}
