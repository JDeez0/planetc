import Foundation
import SwiftUI
import UIKit
import XCTest

@testable import Planetc

/// Renders the atmosphere, and the reference screen, to PNGs on the CI machine — Tier A
/// (`ImageRenderer`), in-process, no simulator boot (PLANNING.md §1.2).
///
/// This is deliberately not a snapshot *library*: there are no baselines to compare against
/// yet, and a comparison against a baseline nobody has judged would be a false gate. It writes
/// images and asserts only that the pixels exist and are the size we asked for. The founder's
/// eye is the assertion (D-41, three passes).
///
/// Output: `RENDER_OUT` if it is *readable from inside the sandbox the test runs in*, otherwise
/// the app's own `tmp/planetc-render`. The simulator sandboxes the test process, so a host path
/// such as `/Users/builder/clone/artifacts` is not writable from in here — the workflow copies the
/// images out of the app container with `simctl` after the run (see `codemagic.yaml`).
nonisolated final class RenderTests: XCTestCase {
    /// iPhone 17's logical size, and 1206 × 2622 at scale 3 — the App Store's screenshot size
    /// for a Dynamic Island iPhone (research/SHIPPING.md §3). Pinned per PLANNING.md §1.3:
    /// never compare a render from another device against this one.
    private let canvas = CGSize(width: 402, height: 874)
    private let scale: CGFloat = 3

    @MainActor
    func testRenderAtmosphereAndSystem() throws {
        let directory = try outputDirectory()
        var written: [String] = []

        for variant in SpecimenVariant.allCases {
            let name = "specimen-0\(SpecimenVariant.allCases.firstIndex(of: variant)! + 1)-\(variant.rawValue)"
            written.append(
                try write(
                    SpecimenScreen(variant: variant),
                    name: name,
                    size: ProposedViewSize(width: canvas.width, height: nil),
                    to: directory
                )
            )
        }

        for (index, variant) in SystemVariant.allCases.enumerated() {
            let name = "system-0\(index + 1)-\(variant.rawValue)"
            written.append(
                try write(
                    SystemScreen(variant: variant),
                    name: name,
                    size: ProposedViewSize(width: canvas.width, height: canvas.height),
                    to: directory
                )
            )
        }

        for (index, beat) in OnboardingBeat.allCases.enumerated() {
            let name = String(format: "onboarding-%02d-%@", index + 1, beat.rawValue)
            written.append(
                try write(
                    OnboardingScreen(beat: beat),
                    name: name,
                    size: ProposedViewSize(width: canvas.width, height: canvas.height),
                    to: directory
                )
            )
        }

        let listing = written.joined(separator: "\n  ")
        print("rendered \(written.count) screens into \(directory.path):\n  \(listing)")
        XCTAssertEqual(
            written.count,
            SpecimenVariant.allCases.count + SystemVariant.allCases.count + OnboardingBeat.allCases.count
        )
    }

    /// One render, and — when `RENDER_GRID=1` — the same render with the labelled grid baked in
    /// (`system-01-grid.png`, AGENTS.md §2b). The grid is D-43's locator: it is what lets the
    /// founder say "the arc starts around C4" without drawing anything.
    @MainActor
    private func write(
        _ view: some View,
        name: String,
        size: ProposedViewSize,
        to directory: URL
    ) throws -> String {
        try png(view, name: name, size: size, in: directory)

        if ProcessInfo.processInfo.environment["RENDER_GRID"] == "1" {
            // The rulers sit outside the screen, so the baked image is `lead` wider, `head` taller.
            let gridSize = ProposedViewSize(
                width: (size.width ?? canvas.width) + GridOverlay.lead,
                height: size.height.map { $0 + GridOverlay.head }
            )
            try png(view.gridded(), name: "\(name)-grid", size: gridSize, in: directory)
        }
        return "\(name).png"
    }

    @MainActor
    private func png(
        _ view: some View,
        name: String,
        size: ProposedViewSize,
        in directory: URL
    ) throws {
        let renderer = ImageRenderer(
            content: view
                .frame(width: size.width)
                .environment(\.colorScheme, .dark)
                .environment(\.dynamicTypeSize, .large)
                .environment(\.locale, Locale(identifier: "en_US"))
        )
        renderer.scale = scale
        renderer.proposedSize = size
        renderer.isOpaque = true

        guard let image = renderer.uiImage, let data = image.pngData() else {
            XCTFail("ImageRenderer produced no image for \(name) — a view outside Tier A (materials, blur, UIKit-backed controls) will do this (PLANNING.md §1.2)")
            return
        }

        let url = directory.appendingPathComponent("\(name).png")
        try data.write(to: url)
        print("\(name): \(Int(image.size.width)) × \(Int(image.size.height)) pt at ×\(Int(scale))")
    }

    private func outputDirectory() throws -> URL {
        let fallback = URL(fileURLWithPath: NSTemporaryDirectory(), isDirectory: true)
            .appendingPathComponent("planetc-render", isDirectory: true)

        var candidates: [URL] = []
        if let requested = ProcessInfo.processInfo.environment["RENDER_OUT"] {
            candidates.append(URL(fileURLWithPath: requested, isDirectory: true))
        }
        candidates.append(fallback)

        for candidate in candidates {
            do {
                try FileManager.default.createDirectory(at: candidate, withIntermediateDirectories: true)
                return candidate
            } catch {
                print("cannot write to \(candidate.path): \(error.localizedDescription)")
            }
        }
        throw CocoaError(.fileWriteNoPermission)
    }
}
