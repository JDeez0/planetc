import SwiftUI

/// The labelled grid D-43 asks for, in the app's own unit: **square cells of 40 pt**, so every edge
/// in the picture is a number that could be typed into the app. Columns are numbered 1…10 across
/// from the left edge and rows count **up** from the foot (D-125) — the bottom-most full cell is 2,
/// the band below it is row 0 and the top edge is 22 — in rulers *outside* the screen: the lines sit
/// over the render, the numbers never do.
///
/// This is debug chrome, not product — so it lives in the test target, never in `Sources`, and the
/// app cannot compile it in, let alone show it. Its colours and sizes are fixed and deliberately
/// outside the token set: a grid must never read as a design value, and `values.md` must never grow
/// rows for it. Only the render test composites it (`RENDER_GRID=1`); the founder's page
/// (`design-notes/index.html`) draws the same grid live, which is the cheap path.
struct GridOverlay: View {
    var cell: CGFloat = GridOverlay.cellSize

    var body: some View {
        ZStack(alignment: .topLeading) {
            GridLines(cell: cell)
            Rulers(cell: cell)
        }
        .allowsHitTesting(false)
    }

    /// 40 pt is five 8 pt steps and ten columns on a 402 pt phone; 20 pt is the finer step.
    static let cellSize: CGFloat = 40
    /// The gutter the row numbers sit in, and the band the column numbers sit in. Both are outside
    /// the screen and both are part of a baked image's size.
    static let lead: CGFloat = 22
    static let head: CGFloat = 16

    static let line = Color.white.opacity(0.22)
    static let number = Color(white: 0.58)
}

extension View {
    /// The render with the grid baked in and its rulers around it: `system-01-grid.png` in the
    /// artifact set (AGENTS.md §2b). The image is `lead` wider and `head` taller than the render,
    /// because the numbers live outside the screen.
    func gridded(cell: CGFloat = GridOverlay.cellSize) -> some View {
        modifier(Gridded(cell: cell))
    }
}

private struct Gridded: ViewModifier {
    var cell: CGFloat

    func body(content: Content) -> some View {
        content
            .overlay { GridLines(cell: cell) }
            .padding(.leading, GridOverlay.lead)
            .padding(.top, GridOverlay.head)
            .overlay(alignment: .topLeading) { Rulers(cell: cell) }
            .allowsHitTesting(false)
    }
}

/// The rules only: one per cell boundary, plus the screen's own edge. Sized from the content, so it
/// needs no knowledge of the canvas.
private struct GridLines: View {
    var cell: CGFloat

    var body: some View {
        GeometryReader { geometry in
            Path { path in
                let size = geometry.size
                let columns = Int((size.width / cell).rounded(.down))
                let rows = Int((size.height / cell).rounded(.down))

                for column in 0...max(0, columns) {
                    let x = min(CGFloat(column) * cell, size.width)
                    path.move(to: CGPoint(x: x, y: 0))
                    path.addLine(to: CGPoint(x: x, y: size.height))
                }
                for row in 0...max(0, rows) {
                    let y = min(CGFloat(row) * cell, size.height)
                    path.move(to: CGPoint(x: 0, y: y))
                    path.addLine(to: CGPoint(x: size.width, y: y))
                }
            }
            .stroke(GridOverlay.line, lineWidth: 0.5)
        }
    }
}

/// The numbers: columns across the head, rows up the lead — the lead is numbered from its foot, so
/// the bottom of the ruler is row 2 and the top of the screen is 22 (D-125). Each sits on its
/// cell's centre line, in the padding the modifier adds, never over the screen.
private struct Rulers: View {
    var cell: CGFloat

    var body: some View {
        GeometryReader { geometry in
            let columns = Int(((geometry.size.width - GridOverlay.lead) / cell).rounded(.down))
            let rows = Int(((geometry.size.height - GridOverlay.head) / cell).rounded(.down))

            ZStack(alignment: .topLeading) {
                ForEach(0..<max(0, columns), id: \.self) { column in
                    Text("\(column + 1)")
                        .font(.system(size: 8.5, weight: .semibold, design: .monospaced))
                        .foregroundStyle(GridOverlay.number)
                        .frame(width: cell, alignment: .center)
                        .offset(x: GridOverlay.lead + CGFloat(column) * cell, y: 2)
                }
                ForEach(0..<max(0, rows), id: \.self) { row in
                    // A cell carries the number of its *top* line, which is how the page names it.
                    Text("\(rows + 1 - row)")
                        .font(.system(size: 8.5, weight: .semibold, design: .monospaced))
                        .foregroundStyle(GridOverlay.number)
                        .frame(width: GridOverlay.lead - 5, alignment: .trailing)
                        .offset(x: 0, y: GridOverlay.head + CGFloat(row) * cell + cell / 2 - 5)
                }
            }
        }
    }
}
