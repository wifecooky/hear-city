# Each clip includes its incoming transition. The soundtrack spans all fifteen.
ADIR := src/afterrain
ABUILD := build/afterrain
APY = cd build && PYTHONPATH=../src $(PYTHON) -m afterrain
ASCENES := $(shell $(PYTHON) $(ADIR)/edit.py)
ACLIPS := $(addprefix $(ABUILD)/clips/,$(addsuffix .mp4,$(ASCENES)))
ALIBS := $(ABUILD)/print.so $(ABUILD)/pond.so
ADRAW := $(addprefix $(ADIR)/,edit.py look.py lake.py canal.py garden.py river.py render.py) \
         src/film.py src/finish.py build/fx.so $(ALIBS) $(wildcard assets/fonts/*.ttf assets/fonts/*.otf)

.PHONY: afterrain afterrain-preview afterrain-sound afterrain-boards afterrain-verify

$(ABUILD) $(ABUILD)/check: | build
	mkdir -p $@

$(ALIBS): $(ABUILD)/%.so: $(ADIR)/%.cpp src/noise.h | $(ABUILD)
	$(CXX) -O3 -ffast-math -std=c++17 -fPIC $(LIB_FLAG) $< -o $@

$(ABUILD)/clips/%.mp4: $(ADRAW)
	$(APY).render --movie $*

$(ABUILD)/audio/mix.wav: $(ADIR)/score.py $(ADIR)/edit.py assets/drop.wav \
        $(addprefix src/beijing/,synth.py mix.py orchestra.py foley.py timeline.py) | build
	$(APY).score

afterrain-boards: build/fx.so | $(ABUILD)/check
	$(APY).boards

afterrain-preview: $(ADRAW)
	$(APY).render --scale .6

afterrain-sound: $(ABUILD)/audio/mix.wav

afterrain: $(ACLIPS) afterrain-sound | outputs
	$(APY).export

afterrain-verify: $(ADRAW)
	$(APY).verify

.PHONY: afterrain-water afterrain-water-remux afterrain-water-sound afterrain-water-verify
$(ABUILD)/quiet-lake/mix.wav: $(ADIR)/quiet_lake.py $(ABUILD)/audio/mix.wav
	$(APY).quiet_lake sound

afterrain-water-sound: $(ABUILD)/quiet-lake/mix.wav

afterrain-water: afterrain afterrain-water-sound
	$(APY).quiet_lake export

# Use the two original v1.4.0 downloads without rendering the scenes again.
afterrain-water-remux: afterrain-water-sound $(ALIBS) build/fx.so | outputs
	$(APY).quiet_lake remux

afterrain-water-verify: $(ALIBS) build/fx.so
	$(APY).quiet_lake verify
