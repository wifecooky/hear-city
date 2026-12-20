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

build/fx.so: src/fx.cpp src/noise.h | build
	$(CXX) -O3 -ffast-math -std=c++17 -fPIC $(LIB_FLAG) $< -o $@

build/%.mkv: src/film.py src/build.py build/fx.so
	cd build && $(PYTHON) ../src/build.py $*

build outputs:
	mkdir -p $@

# Qiandao Lake shares the canvas, typography, fonts and water effects with Hangzhou.
QDIR = src/qiandao
QBUILD = build/qiandao
QPY = cd build && PYTHONPATH=../src $(PYTHON)
QRENDER = $(QPY) ../$(QDIR)/render.py
QSCENES = prologue panorama cruising shoal city station islands cycling sailing dusk night
QCLIPS = $(addprefix $(QBUILD)/,$(addsuffix .mp4,$(QSCENES)))
QCPP = $(QDIR)/terrain.cpp $(QDIR)/reservoir.cpp $(QDIR)/transitions.cpp
QDRAW = src/film.py src/finish.py $(QDIR)/scenes.py $(QDIR)/timeline.py build/fx.so build/qiandao.so

.PHONY: qiandao qiandao-preview qiandao-sound qiandao-verify

$(QBUILD): | build
	mkdir -p $@

build/qiandao.so: $(QCPP) src/noise.h | build
	$(CXX) -O3 -ffast-math -std=c++17 -fPIC $(LIB_FLAG) $(QCPP) -o $@

qiandao-preview: $(QDRAW) $(QDIR)/render.py | outputs
	$(QRENDER) --preview

$(QBUILD)/%.mp4: $(QDRAW) $(QDIR)/render.py | $(QBUILD)
	$(QRENDER) $*

$(QBUILD)/tone.npz: $(QDIR)/score.py $(QDIR)/drop.py $(QDIR)/timeline.py assets/drop.wav | $(QBUILD)
	$(QPY) ../$(QDIR)/score.py

$(QBUILD)/mix.wav: $(QBUILD)/tone.npz $(QDIR)/mix.py
	$(QPY) ../$(QDIR)/mix.py

qiandao-sound: $(QBUILD)/mix.wav

qiandao: $(QCLIPS) qiandao-sound | outputs
	$(QPY) ../$(QDIR)/export.py

qiandao-verify: qiandao-sound
	cd build && PYTHONPATH=../$(QDIR) $(PYTHON) ../tests/verify_qiandao.py

.PHONY: qiandao-cover
qiandao-cover: $(QDRAW) $(QDIR)/cover.py | outputs
	$(QPY) ../$(QDIR)/cover.py

.PHONY: channels-covers
channels-covers:
	$(MAKE) silkcut-cover lake48-cover suzhou-cover chongqing-cover chengdu-cover beijing-postcard-cover harbin-cover nanjing-cover tokyo-cover

.PHONY: qiandao-foley-sound qiandao-foley qiandao-foley-remux qiandao-foley-verify

$(QBUILD)/foley/mix.wav: $(QBUILD)/mix.wav $(QDIR)/foley.py assets/qiandao-rhythm.json
	$(QPY) ../$(QDIR)/foley.py

qiandao-foley-sound: $(QBUILD)/foley/mix.wav

qiandao-foley: $(QCLIPS) qiandao-foley-sound | outputs
	$(QPY) ../$(QDIR)/export.py --foley

qiandao-foley-remux: qiandao-foley-sound | outputs
	$(QPY) ../$(QDIR)/export.py --remux

qiandao-foley-verify: qiandao-foley-sound
	cd build && PYTHONPATH=../$(QDIR) $(PYTHON) ../tests/verify_qiandao.py --foley

# Keep the other films independent of Beijing's shot list.
ifneq ($(filter beijing% build/beijing/%,$(MAKECMDGOALS)),)
include src/beijing/targets.mk
endif

ifneq ($(filter afterrain% build/afterrain/% silkcut% build/silkcut/% lake48% build/lake48/%,$(MAKECMDGOALS)),)
include src/afterrain/targets.mk
endif

ifneq ($(filter silkcut% build/silkcut/% lake48% build/lake48/%,$(MAKECMDGOALS)),)
include src/silkcut/targets.mk
endif

ifneq ($(filter lake48% build/lake48/%,$(MAKECMDGOALS)),)
include src/lake48/targets.mk
endif

ifneq ($(filter suzhou% build/suzhou/%,$(MAKECMDGOALS)),)
include src/suzhou/targets.mk
endif

ifneq ($(filter chongqing% build/chongqing/%,$(MAKECMDGOALS)),)
include src/chongqing/targets.mk
endif

# Reproduce the released 72-second Harbin edit with the in-tree drawing tools.
.PHONY: harbin harbin-check harbin-sound harbin-mux harbin-cover
harbin harbin-check harbin-sound harbin-mux:
	PYTHON="$(PYTHON)" sh src/harbin/build.sh $@

harbin-cover:
	PYTHONPATH=skills/hear-city/scripts $(PYTHON) -B src/harbin/cover.py

# The released Nanjing edit uses the same shot clock for pictures and foley.
include src/nanjing/targets.mk

# Chengdu uses the shared sound and continuity tools with a portrait canvas.
include src/chengdu/targets.mk

include src/tokyo/targets.mk
