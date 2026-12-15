PYTHON ?= python3
CXX ?= c++
LIB_FLAG = -shared
ifeq ($(shell uname -s),Darwin)
LIB_FLAG = -dynamiclib
endif
SCENES = opener lake lilies tea teacup canal tide city night
CLIPS = $(addprefix build/,$(addsuffix .mkv,$(SCENES)))
VOICE = $(wildcard assets/voice/*.wav) assets/voice/lines.txt

.PHONY: preview check render verify sound

preview: build/fx.so sound | outputs
	cd build && $(PYTHON) ../src/preview.py

check: build/fx.so
	cd build && PYTHONPATH=../src $(PYTHON) ../tests/check_motion.py

render: $(CLIPS) sound | outputs
	cd build && $(PYTHON) ../src/finish.py

verify: sound
	cd build && $(PYTHON) ../tests/verify.py

sound: build/mix.done

build/mix.done: src/music.py src/soundmix.py $(VOICE) | build
	cd build && $(PYTHON) ../src/music.py && $(PYTHON) ../src/soundmix.py
	touch $@

build/fx.so: src/fx.cpp | build
	$(CXX) -O3 -ffast-math -std=c++17 -fPIC $(LIB_FLAG) $< -o $@

build/%.mkv: src/film.py src/build.py build/fx.so
	cd build && $(PYTHON) ../src/build.py $*

build outputs:
	mkdir -p $@
