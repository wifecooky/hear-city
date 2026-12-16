# Render the common picture once. Music inputs stay in the ignored build tree.
LDIR := src/lake48
LBUILD := build/lake48
LPY = cd build && PYTHONPATH=../src:../src/qiandao $(PYTHON) -m lake48
LLIBS := $(SLIBS) build/qiandao.so
LDRAW := $(QDRAW) $(SDRAW) $(addprefix $(LDIR)/,render.py crossing.py evening.py)
LCLIPS := $(addprefix $(LBUILD)/clips/,00.mp4 01.mp4 02.mp4 03.mp4 04.mp4 05.mp4 06.mp4 07.mp4 08.mp4 09.mp4 10.mp4 11.mp4)

.PHONY: lake48 lake48-picture lake48-audio lake48-chamber lake48-mux lake48-verify lake48-cover

# The moonlight release uses the same red sail and submerged arch as the first film.
lake48-cover: $(QDRAW) $(QDIR)/cover.py | outputs
	$(QPY) ../$(QDIR)/cover.py --channels-only

$(LBUILD)/clips/%.mp4: $(LDRAW)
	$(LPY).render $*

lake48-picture: $(LCLIPS)
	$(LPY).master picture

lake48-audio: $(LLIBS)
	$(SPY).samples
	$(LPY).sound

lake48-chamber: lake48-picture lake48-audio | outputs
	$(LPY).master mux check

lake48: lake48-picture lake48-audio
lake48 lake48-mux: $(LLIBS) | outputs
	$(LPY).suno
	$(LPY).excerpts

lake48-verify: $(LLIBS)
	$(LPY).suno check
