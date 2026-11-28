import SwiftUI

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
    var extraLineSpacing: CGFloat { max(0, (lineHeight - 1) * size) }

    /// A step at another size, keeping its rhythm — the counter's multiplier line is this.
    func scaled(_ factor: CGFloat) -> Self {
        .init(size: size * factor, lineHeight: lineHeight, tracking: tracking * factor)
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
