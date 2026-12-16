# The picture and the score can be built independently. Never send data to Suno.
SDIR := src/silkcut
SBUILD := build/silkcut
SPY = cd build && PYTHONPATH=../src $(PYTHON) -m silkcut
SCLIPS := $(addprefix $(SBUILD)/clips/,00.mp4 01.mp4 02.mp4 03.mp4 04.mp4 05.mp4 06.mp4 07.mp4 08.mp4 09.mp4 10.mp4 11.mp4 12.mp4 13.mp4 14.mp4 15.mp4)
SLIBS := build/fx.so $(ALIBS) $(SBUILD)/flow.so
SDRAW := $(ADRAW) $(SDIR)/picture.py $(SDIR)/parasol.py $(SDIR)/harvest.py $(SBUILD)/flow.so
.PHONY: silkcut silkcut-picture silkcut-audio silkcut-verify silkcut-mux silkcut-proof silkcut-chamber silkcut-cover

$(SBUILD): | build
	mkdir -p $@/suno

$(SBUILD)/flow.so: $(SDIR)/flow.cpp src/noise.h | $(SBUILD)
	$(CXX) -O3 -ffast-math -std=c++17 -fPIC $(LIB_FLAG) $< -o $@

$(SBUILD)/clips/%.mp4: $(SDRAW) | $(SBUILD)
	$(SPY).picture $*

silkcut-proof: $(SLIBS)
	$(SPY).picture --proof

silkcut-cover: build/fx.so $(ABUILD)/print.so $(SDIR)/cover.py | outputs
	$(SPY).cover

silkcut-picture: $(SCLIPS)
	$(SPY).export picture

silkcut-audio: afterrain-water-sound | $(SBUILD)
	$(SPY).samples
	$(SPY).music
	$(SPY).effects
	$(SPY).mix

silkcut: silkcut-picture silkcut-audio | outputs
	$(SPY).audition

silkcut-chamber: silkcut-picture silkcut-audio | outputs
	$(SPY).export

silkcut-mux: $(SLIBS) | outputs
	$(SPY).audition

silkcut-verify: $(SLIBS)
	$(SPY).verify
