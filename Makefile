CXX = g++
CXXFLAGS = -O3 -std=c++20 -Wall -Wextra

.PHONY: all build verify verify-fast clean

all: build

build: build/verify_n3_to_n7_all build/explore_deep

build/verify_n3_to_n7_all: scripts/verify_n3_to_n7_all.cpp
	@mkdir -p build
	$(CXX) $(CXXFLAGS) $< -o $@

build/explore_deep: scripts/explore_deep.cpp
	@mkdir -p build
	$(CXX) $(CXXFLAGS) $< -o $@

verify-fast: build
	python3 scripts/verify_all_theorems.py
	./build/verify_n3_to_n7_all
	./build/explore_deep
	python3 scripts/verify_levelset_and_ternary.py

verify: verify-fast
	python3 scripts/certify_no_unbounded_N.py

clean:
	rm -rf build scripts/__pycache__
