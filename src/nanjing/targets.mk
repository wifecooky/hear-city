NJ := src/nanjing
NJB := build/nanjing
NJPY = PYTHONPATH=skills/hear-city/scripts:src $(PYTHON) -B

.PHONY: nanjing nanjing-check nanjing-picture nanjing-sound nanjing-mux

$(NJB)/qinhuai.so: $(NJ)/qinhuai.cpp
	mkdir -p $(NJB)
	$(CXX) -std=c++17 -O3 -ffast-math -fPIC $(LIB_FLAG) $< -o $@

nanjing-check: $(NJB)/qinhuai.so
	$(NJPY) $(NJ)/movie.py check

nanjing-picture: nanjing-check
	$(NJPY) $(NJ)/movie.py master

nanjing-sound:
	$(NJPY) $(NJ)/sound.py

nanjing: nanjing-picture nanjing-sound
	$(NJPY) $(NJ)/finish.py

nanjing-mux: nanjing-check nanjing-sound
	$(NJPY) $(NJ)/finish.py

.PHONY: nanjing-cover
nanjing-cover: $(NJB)/qinhuai.so
	$(NJPY) $(NJ)/cover.py
