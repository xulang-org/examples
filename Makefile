EXAMPLE ?= 01_hello
.PHONY: run check build
run check build:
	./scripts/example.sh $@ "$(EXAMPLE)"

.PHONY: wasm stdlib-ext xum nexus xuos
wasm:
	$(MAKE) run EXAMPLE=52_wasm

stdlib-ext:
	@for ex in 54_json_xun 55_crypto_security 56_archive_compress 57_simd_tensor; do \
		$(MAKE) run EXAMPLE="$$ex" || exit 1; \
	done

xum:
	@for ex in 58_xum_audio_dsp 59_xum_mp4_container 60_xum_pipeline_subtitles; do \
		$(MAKE) run EXAMPLE="$$ex" || exit 1; \
	done

nexus:
	@for ex in 61_nexus_ecs_parallel 62_nexus_nav_ai 63_nexus_csg_modeling 64_nexus_physics_audio; do \
		$(MAKE) run EXAMPLE="$$ex" || exit 1; \
	done

xuos:
	@for ex in 65_xuos_xex_inspector 66_xuos_hosted_app 67_xuos_darwin_mach 68_xuos_xucore_cap 69_xuos_embedded_rv32; do \
		$(MAKE) run EXAMPLE="$$ex" || exit 1; \
	done

UI ?= workbench
UI_ARGS ?=
.PHONY: ui-list ui-check ui-build ui-run
ui-list:
	python3 scripts/ui_examples.py list
ui-check:
	python3 scripts/ui_examples.py check "$(UI)" $(UI_ARGS)
ui-build:
	python3 scripts/ui_examples.py build "$(UI)" $(UI_ARGS)
ui-run:
	python3 scripts/ui_examples.py run "$(UI)" $(UI_ARGS)
