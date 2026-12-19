CHENGDU_MODULES := build/chengdu/build/stage.so build/chengdu/build/water.so

build/chengdu/build/%.so: src/chengdu/%.cpp
	mkdir -p $(@D)
	$(CXX) -std=c++17 -O3 -ffast-math -fPIC $(LIB_FLAG) $< -o $@

CHENGDU_TARGETS := chengdu chengdu-check chengdu-sound chengdu-picture chengdu-mux chengdu-cover
.PHONY: $(CHENGDU_TARGETS)
chengdu-cover: build/chengdu/build/water.so
chengdu chengdu-check chengdu-picture chengdu-mux: $(CHENGDU_MODULES)
$(CHENGDU_TARGETS):
	PYTHON="$(PYTHON)" sh src/chengdu/build.sh $@
