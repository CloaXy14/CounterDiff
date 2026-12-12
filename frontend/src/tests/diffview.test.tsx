import "@testing-library/jest-dom/vitest";
import { cleanup, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it } from "vitest";
import { DiffView } from "../components/DiffView";
import type { DiffChunk } from "../lib/schemas";

const URL = "https://competitor.example/pricing";

function chunk(before: string, after: string, url = URL): DiffChunk {
  return {
    chunk_id: `c-${before}-${after}`,
    url,
    section_label: "Pricing",
    kind: "p",
    op: "modified",
    before_text: before,
    after_text: after,
    score: 0.9,
    numeric_delta: true,
    keyword_delta: false,
    keywords_added: [],
    keywords_removed: [],
    material: true,
  };
}

const NOTE = /Fetched from the EU \(Frankfurt\)/i;

afterEach(cleanup);

describe("F5 region note under price diffs", () => {
  it.each([
    ["€49/mo", "€59/mo"],
    ["$49 per seat", "$59 per seat"],
    ["49 EUR", "59 EUR"],
    ["Pro: 49 €", "Pro: 59 €"],
  ])("shows the note for a live-fetched price change (%s → %s)", (b, a) => {
    render(<DiffView chunks={[chunk(b, a)]} liveFetchedUrls={new Set([URL])} />);
    expect(screen.getByText(NOTE)).toBeInTheDocument();
  });

  it("hides the note for non-price text, non-live sources and other URLs", () => {
    render(
      <>
        <DiffView
          chunks={[chunk("Built for teams", "Built for 50+ teams")]}
          liveFetchedUrls={new Set([URL])}
        />
        <DiffView chunks={[chunk("€49/mo", "€59/mo")]} />
        <DiffView
          chunks={[chunk("€49/mo", "€59/mo", "https://other.example/")]}
          liveFetchedUrls={new Set([URL])}
        />
      </>,
    );
    expect(screen.queryByText(NOTE)).not.toBeInTheDocument();
  });
});
