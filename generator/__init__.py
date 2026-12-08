"""Generator for the nomadx3dg profile README.

Layout
  config/profile.json   all copy, links, skills and projects (edit this)
  config/icons.json     monochrome icon paths used by badges and buttons
  generator/            rendering code (tokens, svg primitives, components, GitHub data)
  assets/               generated SVGs, committed so the profile works without the generator
  data/cache.json       last valid GitHub snapshot, used whenever the API is unavailable

Run `python -m generator` to rebuild and `python -m generator.check` to validate.
Standard library only.
"""
