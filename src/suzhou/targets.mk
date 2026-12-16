# The repository carries the matching version of hear-city, including its drawing backend.
SZ := src/suzhou
SZB := build/suzhou
SZTOOLS := skills/hear-city/scripts
SZPY = PYTHONPATH=$(SZTOOLS):$(SZ):src $(PYTHON) -B
SZCLIPS := $(addprefix $(SZB)/s,00.mp4 01.mp4 02.mp4 03.mp4 04.mp4 05.mp4 06.mp4 07.mp4 08.mp4 09.mp4)
SZDRAW := $(addprefix $(SZ)/,art.py aperture.py banks.py course.py garden_detail.py locations.py motion.py skiff.py walk.py water.py film.json) \
          $(addprefix $(SZTOOLS)/,ink.py render.py story.py media.py) $(wildcard assets/fonts/*.ttf assets/fonts/*.otf)
SZDSP := $(addprefix src/beijing/,synth.py mix.py orchestra.py foley.py timeline.py)
.PHONY: suzhou suzhou-check suzhou-picture suzhou-audio suzhou-proof suzhou-cover suzhou-foley suzhou-verify suzhou-review

$(SZB): | build
	mkdir -p $@

$(SZB)/ripples.so: $(SZ)/canal.cpp src/afterrain/print.cpp src/noise.h | $(SZB)
	$(CXX) -std=c++17 -O3 -fPIC -ffast-math $(LIB_FLAG) -Isrc $(filter %.cpp,$^) -o $@

suzhou-check: | $(SZB)
	$(SZPY) tests/test_suzhou.py
	$(SZPY) $(SZ)/tracks.py
	$(SZPY) $(SZTOOLS)/continuity.py $(SZ) --tracks $(SZB)/continuity.json --strict

suzhou-proof: $(SZB)/ripples.so | suzhou-check
	$(SZPY) $(SZ)/inspect_frames.py 2.8 9.6 16.37 17.68 23.8 32.24 46.8 61.6

suzhou-cover: $(SZB)/ripples.so | outputs
	$(SZPY) $(SZ)/cover.py

$(SZB)/s%.mp4: $(SZB)/ripples.so $(SZDRAW) | suzhou-check
	$(SZPY) $(SZ)/motion.py $*

$(SZB)/master.mp4: $(SZCLIPS)
	printf "file '%s'\n" $(notdir $(SZCLIPS)) > $(SZB)/parts.txt
	ffmpeg -nostdin -v error -xerror -y -f concat -safe 0 -i $(SZB)/parts.txt -c copy -movflags +faststart $(SZB)/master.part.mp4
	mv $(SZB)/master.part.mp4 $@

suzhou-picture: $(SZB)/master.mp4

$(SZB)/course.wav: $(SZ)/foley.py $(SZ)/sound.py $(SZ)/film.json $(SZ)/locations.py $(SZDSP) assets/suzhou/water.wav $(SZTOOLS)/cues.py | $(SZB)
	$(SZPY) $(SZ)/foley.py
	$(SZPY) $(SZ)/sound.py

suzhou-audio: $(SZB)/course.wav

suzhou suzhou-foley: suzhou-picture suzhou-audio | outputs
	$(SZPY) $(SZ)/finish.py $(if $(filter suzhou-foley,$@),foley,mix)

suzhou-review: suzhou-picture
suzhou-verify suzhou-review: suzhou-check
	$(SZPY) $(SZ)/finish.py $(if $(filter suzhou-review,$@),review,verify)
