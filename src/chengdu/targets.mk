CHENGDU_MODULES := build/chengdu/build/stage.so build/chengdu/build/water.so

build/chengdu/build/%.so: src/chengdu/%.cpp
	mkdir -p $(@D)
	$(CXX) -std=c++17 -O3 -ffast-math -fPIC $(LIB_FLAG) $< -o $@

.PHONY: chengdu chengdu-check chengdu-sound chengdu-picture chengdu-mux
chengdu chengdu-check chengdu-picture chengdu-mux: $(CHENGDU_MODULES)
chengdu chengdu-check chengdu-sound chengdu-picture chengdu-mux:
	PYTHON="$(PYTHON)" sh src/chengdu/build.sh $@
