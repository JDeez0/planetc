import SwiftUI

/// The atmosphere, rendered rather than offered as a line-up (D-109).
///
/// Two sheets, both at real values and real device width, so the only question they ask is
/// "is this the app?" rather than "which of these five do you prefer?". SF Pro and the exact
/// point sizes are things a browser cannot draw (D-44), which is why this exists as Swift.
enum SpecimenVariant: String, CaseIterable, Sendable {
    case type
    case colour
}

struct SpecimenScreen: View {
    var variant: SpecimenVariant
    var width: CGFloat = 402

    var body: some View {
        ZStack(alignment: .topLeading) {
            Tokens.Palette.base
            VStack(alignment: .leading, spacing: 28) {
                switch variant {
                case .type: typeSheet
                case .colour: colourSheet
                }
            }
            .padding(.horizontal, Tokens.Chrome.gutter)
            .padding(.vertical, Tokens.Chrome.topAir)
        }
        .frame(width: width)
    }

    // MARK: - type

    private var typeSheet: some View {
        VStack(alignment: .leading, spacing: 24) {
            row("counter", Tokens.TypeScale.counter, Tokens.TypeScale.Weight.semibold) {
                Text("1,284")
            }
            row("counter × 0.62", Tokens.TypeScale.counter.scaled(0.62), Tokens.TypeScale.Weight.medium) {
                Text("2×")
            }
            row("statement", Tokens.TypeScale.statement, Tokens.TypeScale.Weight.regular) {
                Text("To take a dub, swipe up twice")
            }
            row("body", Tokens.TypeScale.body, Tokens.TypeScale.Weight.regular) {
                Text("Every dub you throw at this planet pays once a day. The sun pays every time, whatever you throw at it.")
            }
            row("body · the old label", Tokens.TypeScale.body, Tokens.TypeScale.Weight.medium, color: Tokens.Palette.textMuted) {
                Text("DIM UNTIL TOMORROW")
            }
            row("body · the old caption", Tokens.TypeScale.body, Tokens.TypeScale.Weight.regular, color: Tokens.Palette.textFaint) {
                Text("Thu 27 Nov · 1 dub · 2 points")
            }
            row("wordmark", Tokens.TypeScale.wordmark, Tokens.TypeScale.Weight.semibold, color: Tokens.Palette.textMuted) {
                Text("planetc")
            }
            row("numerals", Tokens.TypeScale.body, Tokens.TypeScale.Weight.regular) {
                Text("1111111111")
            }
            row("numerals", Tokens.TypeScale.body, Tokens.TypeScale.Weight.regular) {
                Text("1,284 · 90 · 7.5 · 30")
            }
        }
    }

    private func row(
        _ name: String,
        _ step: Tokens.TypeScale.Step,
        _ weight: Font.Weight,
        color: Color = Tokens.Palette.text,
        @ViewBuilder content: () -> some View
    ) -> some View {
        VStack(alignment: .leading, spacing: 6) {
            Text("\(name) · \(Int(step.size)) · \(String(format: "%.2f", step.lineHeight)) · \(String(format: "%+.1f", step.tracking))")
                .typeStyle(Tokens.TypeScale.body, color: Tokens.Palette.textFaint)
            content().typeStyle(step, weight: weight, color: color)
                .fixedSize(horizontal: false, vertical: true)
        }
    }

    // MARK: - colour

    private var colourSheet: some View {
        VStack(alignment: .leading, spacing: 24) {
            Text("the dark").typeStyle(Tokens.TypeScale.body, color: Tokens.Palette.textFaint)

            VStack(spacing: 0) {
                Text("1,284")
                    .typeStyle(Tokens.TypeScale.counter, weight: Tokens.TypeScale.Weight.semibold)
                Text("2×")
                    .typeStyle(
                        Tokens.TypeScale.counter.scaled(0.62),
                        weight: Tokens.TypeScale.Weight.medium,
                        color: Tokens.Palette.textMuted
                    )
                Text("DIM UNTIL TOMORROW")
                    .typeStyle(Tokens.TypeScale.body, weight: Tokens.TypeScale.Weight.medium, color: Tokens.Palette.textFaint)
                    .padding(.top, 8)
            }

            Text("the five colourways, fresh over spent").typeStyle(
                Tokens.TypeScale.body,
                color: Tokens.Palette.textFaint
            )

            HStack(spacing: 14) {
                ForEach(Array(Tokens.Palette.planets.enumerated()), id: \.offset) { entry in
                    VStack(spacing: 12) {
                        Circle()
                            .fill(
                                RadialGradient(
                                    gradient: Gradient(colors: [entry.element, entry.element.opacity(0.55)]),
                                    center: UnitPoint(x: 0.34, y: 0.30),
                                    startRadius: 2,
                                    endRadius: 28
                                )
                            )
                            .frame(width: 56, height: 56)
                        Circle()
                            .fill(
                                RadialGradient(
                                    gradient: Gradient(colors: [entry.element, entry.element.opacity(0.55)]),
                                    center: UnitPoint(x: 0.34, y: 0.30),
                                    startRadius: 2,
                                    endRadius: 28
                                )
                            )
                            .frame(width: 56, height: 56)
                            .spent()
                    }
                }
            }

            Text("the sun, at 132").typeStyle(Tokens.TypeScale.body, color: Tokens.Palette.textFaint)

            // The glow reaches 1.9 × the diameter, so it is clipped to the column rather than
            // widening the sheet. The body itself is judged unclipped.
            ZStack {
                SunBody()
            }
            .frame(width: width - Tokens.Chrome.gutter * 2, height: 300)
            .clipped()

            Text("the arc's two weights").typeStyle(Tokens.TypeScale.body, color: Tokens.Palette.textFaint)

            HStack(spacing: 0) {
                Capsule()
                    .fill(Tokens.Palette.textFaint.opacity(0.22))
                    .frame(width: 120, height: Tokens.Arc.width)
                Capsule()
                    .fill(Tokens.Palette.planet1.opacity(0.85))
                    .frame(width: 120, height: Tokens.Arc.width)
            }
        }
    }
}
