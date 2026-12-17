# Portrait composition reuses the original 48 fps timeline and two native libraries.
CQP := $(CQ)/portrait
CQPB := $(CQB)/portrait
CQPO := outputs/听见重庆-过江竖屏版
CQPCLIPS := $(addprefix $(CQPB)/,$(notdir $(CQCLIPS)))
CQPDRAW := $(addprefix $(CQP)/,portrait.py day9.py supper.py river9.py)
CHONGQING_MIX ?= $(CQPB)/foley.m4a

.PHONY: chongqing-portrait chongqing-portrait-cover chongqing-portrait-proof chongqing-portrait-verify

$(CQPB) $(CQPO):
	mkdir -p $@

chongqing-portrait-cover: $(CQLIBS) | $(CQPO)
	$(CQPY) $(CQP)/poster.py $(CQPO)/chongqing-portrait-9x16.jpg

chongqing-portrait-proof: chongqing-check | $(CQPB)
	$(CQPY) $(CQP)/portrait.py proof proof.jpg 1.28 5.4 10.6 19.3 21.5 25.18 28.18 35.3 36.6 40.2 45.4 50.3 59.84 63.5 70.25

$(CQPB)/reel%.mp4: $(CQLIBS) $(CQDRAW) $(CQPDRAW) | $(CQPB) chongqing-check
	$(CQPY) $(CQP)/portrait.py $*

$(CQPB)/foley.m4a: $(CQB)/effects.wav | $(CQPB)
	ffmpeg -nostdin -v error -xerror -y -i $< -c:a aac -b:a 288k $(CQPB)/foley.part.m4a
	mv $(CQPB)/foley.part.m4a $@

# A supplied mix can have spaces in its path. Only the default Foley needs building.
CQPAUDIO := $(if $(filter $(CQPB)/foley.m4a,$(CHONGQING_MIX)),$(CQPB)/foley.m4a)

chongqing-portrait: $(CQPCLIPS) $(CQPAUDIO) | $(CQPO)
	$(CQPY) $(CQP)/assemble.py "$(CHONGQING_MIX)" $(CQPO)

chongqing-portrait-verify: $(CQLIBS) $(CQPAUDIO) | $(CQPB)
	$(CQPY) $(CQP)/check.py "$(CHONGQING_MIX)" $(CQPO)
