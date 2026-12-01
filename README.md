# nellyro.github.io

Source of my portfolio site: **[nellyro.github.io](https://nellyro.github.io)**.

A plain static site (HTML and CSS, no JavaScript or tracking) generated from one data file:

* `src/projects.json`: the project case studies (question, data, approach, results, tools).
* `src/build.py`: the page templates and the home and About page text. Set `LINKEDIN` or `CV_FILE`
  at the top to add those buttons.
* `assets/`: stylesheet, favicon and the charts from each project repository.

To update the site, edit those files and run:

```bash
python3 src/build.py
```

then commit and push; GitHub Pages publishes the `main` branch.

© 2026 Nelly Eke Okoroafo. Project charts come from my repositories at [github.com/NellyRo](https://github.com/NellyRo).
