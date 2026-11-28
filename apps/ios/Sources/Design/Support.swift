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

    /// The distance from the top of the type's line box to its first baseline. Placing *this*,
    /// not the box's top, is what puts a baseline on a grid line (D-118).
    var firstBaseline: CGFloat { UIFont.systemFont(ofSize: size).ascender }

    /// A step at another size, keeping its rhythm — the counter's multiplier line is this.
    func scaled(_ factor: CGFloat) -> Self {
        .init(size: size * factor, lineHeight: lineHeight, tracking: tracking * factor)
    }
}

/// Copy or chrome placed against the grid: the first baseline on a named line, the left edge on
/// the gutter, and — when `right` is given — the right edge on a named cell, `9.5` being 380 pt on
/// a 402 pt screen (D-118). Lines and cells are in `Tokens.Grid.cell` units, halves allowed.
struct Placed<Content: View>: View {
    let line: CGFloat
    let baseline: CGFloat
    var left: CGFloat = Tokens.Chrome.gutter
    var right: CGFloat? = nil
    let canvasWidth: CGFloat
    @ViewBuilder let content: () -> Content

    var body: some View {
        let rightEdge = right.map { $0 * Tokens.Grid.cell } ?? (canvasWidth - Tokens.Chrome.gutter)
        content()
            .frame(width: max(0, rightEdge - left), alignment: right == nil ? .leading : .trailing)
            .offset(x: left, y: line * Tokens.Grid.cell - baseline)
    }
}

/// One run of copy with its first baseline on a grid line. `line` 10 is 400 pt, because a cell is
/// `Tokens.Grid.cell`. Nothing here invents a spacing: the line number is the spacing (D-118).
struct OnGrid: View {
    let text: String
    var step: Tokens.TypeScale.Step = Tokens.TypeScale.statement
    var weight: Font.Weight = Tokens.TypeScale.Weight.regular
    var color: Color = Tokens.Palette.textMuted
    let line: CGFloat
    var right: CGFloat? = nil
    let canvasWidth: CGFloat

    var body: some View {
        Placed(line: line, baseline: step.firstBaseline, right: right, canvasWidth: canvasWidth) {
            Text(text)
                .typeStyle(step, weight: weight, color: color)
                .multilineTextAlignment(right == nil ? .leading : .trailing)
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
