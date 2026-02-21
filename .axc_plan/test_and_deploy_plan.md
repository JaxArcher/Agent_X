# Agent X Coder — Test & Deploy Plan

## Phase 1: Unit/Module Import Test
- [ ] Verify every `src/*.py` file compiles without syntax errors
- [ ] Verify all imports resolve

## Phase 2: Component Tests
- [ ] Run existing tests: test_memory, test_graph, test_git, test_pc_control, test_planning, test_project_management, test_voice
- [ ] Fix any failures

## Phase 3: Integration Test
- [ ] Run test_integration.py
- [ ] Fix any failures

## Phase 4: GUI Smoke Test
- [ ] Launch main.py and verify GUI opens without crash

## Phase 5: Package as Deployable App
- [ ] Create setup.py / pyproject.toml
- [ ] Create build script (PyInstaller)
- [ ] Build executable
- [ ] Verify executable runs
