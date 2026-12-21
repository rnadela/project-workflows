// Single source for the index page. To add a doc: append to a project's `docs`.
// To add a project: append a new entry to `projects`.
// type: short label shown as a tag (e.g. "Swimlane", "Prototype", "Flow map", "Spec").
// updated: YYYY-MM-DD.
// technical: true on a doc adds a "Technical only" tag (label only, page stays public).
// hidden: true on a project or doc removes it from the index (page URL stays live).
window.CATALOG = {
  projects: [
    {
      id: "daloy",
      name: "Daloy",
      summary: "Architecture decisions.",
      docs: [
        {
          title: "Parallel module loops",
          path: "daloy/parallel-module-loops/",
          type: "Flow map",
          technical: true,
          updated: "2026-12-09",
          summary:
            "How two module loops run side by side: ticket status across worktrees, what can go wrong, and the commands to run them.",
        },
        {
          title: "Daloy module split",
          path: "daloy/module-split/",
          type: "Decision record",
          technical: true,
          updated: "2026-12-21",
          summary:
            "Accepted decision for each Daloy instance to build only the modules it installs: how it works, prototype results, costs and open questions.",
        },
      ],
    },
    {
      id: "egg-booking",
      name: "Egg Booking",
      summary: "Egg Booking System, first release.",
      docs: [
        {
          title: "How the egg booking system works",
          path: "egg-booking/how-it-works/",
          type: "Swimlane",
          updated: "2026-12-06",
          summary:
            "Order to payment by who does each step, built-in rules and open decisions, plus a technical tab with the architecture.",
        },
      ],
    },
    {
      id: "solea",
      name: "Solea",
      summary: "Guest flow previews and the Daloy proposal.",
      docs: [
        {
          title: "Daloy for Solea Hotels",
          path: "solea/proposal/",
          type: "Proposal",
          updated: "2026-12-21",
          summary:
            "Four-phase proposal: modules and what each covers, timeline to June 2027, fixed prices and payment schedule.",
        },
        {
          title: "Guest flow map",
          path: "solea/guest-flow/",
          type: "Flow map",
          updated: "2026-12-04",
          summary:
            "Guest journey, swimlane by user, QR entry + Solea Squad (including walk-in guests), and architecture: current app vs ecosystem.",
        },
      ],
    },
  ],
};
