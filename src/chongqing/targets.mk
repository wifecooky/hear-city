CQ := src/chongqing
CQB := build/chongqing
CQTOOLS := skills/hear-city/scripts
CQPY = PYTHONPATH=$(CQTOOLS):$(CQ):src $(PYTHON) -B
CQCLIPS := $(addprefix $(CQB)/reel,00.mp4 01.mp4 02.mp4 03.mp4 04.mp4 05.mp4 06.mp4 07.mp4 08.mp4 09.mp4 10.mp4)
CQDRAW := $(addprefix $(CQ)/,locations.py art.py motion.py scenery.py streets.py traveller.py railway.py hotpot.py passage.py evening.py film.json) \
          $(addprefix $(CQTOOLS)/,ink.py render.py story.py media.py) $(wildcard assets/fonts/*.ttf assets/fonts/*.otf)
CQLIBS := $(CQB)/river.so $(CQB)/liquid.so

.PHONY: chongqing chongqing-check chongqing-proof chongqing-cover chongqing-picture chongqing-audio chongqing-foley chongqing-verify chongqing-review

$(CQB): | build
	mkdir -p $@

$(CQB)/river.so: $(CQ)/river.cpp src/afterrain/print.cpp src/noise.h | $(CQB)
	$(CXX) -std=c++17 -O3 -fPIC -ffast-math $(LIB_FLAG) -Isrc $(filter %.cpp,$^) -o $@

$(CQB)/liquid.so: $(CQ)/liquid.cpp src/noise.h | $(CQB)
	$(CXX) -std=c++17 -O3 -fPIC -ffast-math $(LIB_FLAG) -Isrc $< -o $@

chongqing-check: $(CQLIBS)
	$(CQPY) $(CQ)/tracks.py
	$(CQPY) $(CQTOOLS)/continuity.py $(CQ) --tracks $(CQB)/continuity.json --strict

chongqing-cover: $(CQLIBS) | outputs
	$(CQPY) $(CQ)/cover.py

chongqing-proof: chongqing-check
	$(CQPY) $(CQ)/motion.py proof proof.jpg 1.28 6.35 9.9 20.7 25.18 28.18 35.13 39.25 45.4 50.3 59.84 70.25

$(CQB)/reel%.mp4: $(CQLIBS) $(CQDRAW) | chongqing-check
	$(CQPY) $(CQ)/motion.py $*

$(CQB)/master.mp4: $(CQCLIPS)
	printf "file '%s'\n" $(notdir $(CQCLIPS)) > $(CQB)/parts.txt
	ffmpeg -nostdin -v error -xerror -y -f concat -safe 0 -i $(CQB)/parts.txt -c copy -movflags +faststart $(CQB)/master.part.mp4
	mv $(CQB)/master.part.mp4 $@

chongqing-picture: $(CQB)/master.mp4

$(CQB)/effects.wav: $(CQ)/sound.py $(CQ)/film.json $(CQ)/traveller.py $(CQ)/railway.py $(CQ)/scenery.py $(CQ)/locations.py $(CQTOOLS)/cues.py $(CQTOOLS)/media.py $(CQTOOLS)/story.py $(CQB)/river.so
	$(CQPY) $(CQ)/sound.py
	$(CQPY) $(CQTOOLS)/cues.py $(CQB)
	mv $(CQB)/build/effects.wav $@

chongqing-audio: $(CQB)/effects.wav

chongqing chongqing-foley: chongqing-picture chongqing-audio | outputs
	$(CQPY) $(CQ)/finish.py $(if $(filter chongqing-foley,$@),foley,mix)

chongqing-review: chongqing-picture
chongqing-verify chongqing-review: chongqing-check
	$(CQPY) $(CQ)/finish.py $(if $(filter chongqing-review,$@),review,verify)

include $(CQ)/portrait/targets.mk
