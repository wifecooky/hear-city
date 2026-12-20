# The four-season film uses the repository's Skia renderer and sound tools.
TK := src/tokyo
TKPY = PYTHONPATH=skills/hear-city/scripts:src $(PYTHON) -B

.PHONY: tokyo tokyo-check tokyo-picture tokyo-foley tokyo-sound tokyo-mux

tokyo-foley:
	$(TKPY) $(TK)/samples.py
	$(TKPY) $(TK)/foley.py

tokyo-check: tokyo-foley
	$(TKPY) $(TK)/movie.py check
	$(TKPY) $(TK)/check48.py

tokyo-picture: tokyo-check
	$(TKPY) $(TK)/movie.py master

tokyo-sound: tokyo-foley
	$(TKPY) $(TK)/soundtrack.py

tokyo: tokyo-picture tokyo-sound
	$(TKPY) $(TK)/finish.py

tokyo-mux: tokyo-check tokyo-sound
	$(TKPY) $(TK)/finish.py

.PHONY: tokyo-cover
tokyo-cover:
	$(TKPY) $(TK)/cover.py
