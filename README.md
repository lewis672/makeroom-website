# MakeRoom preview engine (not published)

Builds a one-page website preview from a spec.

    python3 engine/build3.py specs/<slug>.json   # see build3.py for output path

- specs/: one JSON per prospect, facts sourced only from the firm's own site or Which? listing
- links.json: published preview links
- Published previews live on main under preview/<slug>-<sha1('mr-'+slug)[:5]>/
