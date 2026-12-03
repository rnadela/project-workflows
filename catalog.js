// Single source for the index page. To add a doc: append to a project's `docs`.
// To add a project: append a new entry to `projects`.
// type: short label shown as a tag (e.g. "Swimlane", "Prototype", "Flow map", "Spec").
// updated: YYYY-MM-DD.
// hidden: true on a project or doc removes it from the index (page URL stays live).
window.CATALOG = {
  projects: [
    {
      id: "agapay",
      name: "Agapay",
      hidden: true,
      summary: "Program workflow previews.",
      docs: [
        {
          title: "Program workflow swimlane",
          path: "agapay/swimlane/",
          type: "Swimlane",
          updated: "2026-11-12",
          summary:
            "End-to-end process by role, from setup and enrollment to payment. Hover a step for details.",
        },
        {
          title: "Clickable workflow prototype",
          path: "agapay/prototype/",
          type: "Prototype",
          updated: "2026-11-12",
          summary:
            "Every screen of the Admin Dashboard, Institution Dashboard, and Counter Terminal, with guided journeys.",
        },
      ],
    },
    {
      id: "solea",
      name: "Solea",
      summary: "Guest flow previews.",
      docs: [
        {
          title: "Guest flow map",
          path: "solea/guest-flow/",
          type: "Flow map",
          updated: "2026-12-04",
          summary:
            "Guest journey, swimlane by user, QR entry + Solea Squad, and architecture: current app vs ecosystem.",
        },
      ],
    },
  ],
};
