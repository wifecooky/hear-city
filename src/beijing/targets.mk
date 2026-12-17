# Both frame rates use the same edit. A shot includes its incoming transition.
BDIR := src/beijing
BBUILD := build/beijing
BPY = cd build && PYTHONPATH=../src $(PYTHON)
BSCENES := $(shell $(PYTHON) $(BDIR)/timeline.py)
BDRAW := $(addprefix $(BDIR)/,render.py timeline.py morning.py imperial.py evening.py \
         art.py architecture.py walk.py bike.py pigeon.py wing.py arrival.py) \
         src/film.py src/finish.py build/fx.so $(wildcard assets/fonts/*.ttf assets/fonts/*.otf)
B24 := $(addprefix $(BBUILD)/24/,$(addsuffix .mp4,$(BSCENES)))
B48 := $(addprefix $(BBUILD)/48/,$(addsuffix .mp4,$(BSCENES)))

.PHONY: beijing-preview beijing-cover
beijing-preview: $(BDRAW) | outputs
	$(BPY) -m beijing.render --preview

beijing-cover: $(BDRAW) | outputs
	$(BPY) -m beijing.render --cover

$(BBUILD)/24/%.mp4: $(BDRAW)
	$(BPY) -m beijing.render --fps 24 --shot $*

$(BBUILD)/48/%.mp4: $(BDRAW)
	$(BPY) -m beijing.render --fps 48 --shot $*

.PHONY: beijing-sound
beijing-sound: $(BBUILD)/audio/mix.wav

$(BBUILD)/audio/mix.wav: $(addprefix $(BDIR)/,timeline.py synth.py orchestra.py foley.py mix.py) | build
	$(BPY) -m beijing.mix

BEXPORT = $(BPY) -m beijing.export
$(BBUILD)/audio/stereo.m4a: $(BBUILD)/audio/mix.wav $(BDIR)/export.py
	$(BEXPORT) audio

.PHONY: beijing beijing-24 beijing-48 beijing-reels
beijing: beijing-cover beijing-reels

beijing-24: $(B24) $(BBUILD)/audio/stereo.m4a | outputs
	$(BEXPORT) standard

beijing-48: $(B48) $(BBUILD)/audio/stereo.m4a | outputs
	$(BEXPORT) smooth

beijing-reels: beijing-24 beijing-48
	$(BEXPORT) reels

.PHONY: beijing-check beijing-verify
beijing-check: $(BDRAW)
	$(BPY) ../tests/check_beijing_motion.py

beijing-verify: beijing-check
	$(BPY) ../tests/verify_beijing.py

# Only this explicit target refreshes the tracked examples in docs/.
.PHONY: beijing-docs
beijing-docs: beijing-preview beijing-sound
	cp outputs/beijing/title.jpg docs/beijing-cover.jpg
	cp $(BBUILD)/audio/first-whistle.wav docs/beijing-whistle.wav
	printf "file '%s.jpg'\n" dawn qianmen corner overlook lake home > outputs/beijing/selection.txt
	ffmpeg -nostdin -v error -y -f concat -i outputs/beijing/selection.txt \
	    -vf 'scale=512:288:flags=lanczos,tile=3x2' -frames:v 1 -q:v 2 -update 1 docs/beijing-scenes.jpg

# The 80-second postcard uses an isolated edit and leaves the 60-second film intact.
.PHONY: beijing-postcard beijing-postcard-check beijing-postcard-sound beijing-postcard-mux
beijing-postcard beijing-postcard-check beijing-postcard-sound beijing-postcard-mux:
	PYTHON="$(PYTHON)" CXX="$(CXX)" sh src/beijing/postcard/build.sh $@
