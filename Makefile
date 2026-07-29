.PHONY: install test smoke ui api perf allure ci clean

install:
	pip install -r requirements.txt
	playwright install chromium

test:
	pytest tests/ --alluredir=allure-results

smoke:
	pytest tests/ -m smoke --alluredir=allure-results

ui:
	pytest tests/ui/ --alluredir=allure-results

api:
	pytest tests/api/ --alluredir=allure-results

perf:
	pytest tests/performance/ --alluredir=allure-results

allure:
	allure generate allure-results --clean -o allure-report
	allure open allure-report

parallel:
	pytest tests/ui/ -n 3 --alluredir=allure-results

clean:
	rm -rf allure-results allure-report test-results playwright-report .pytest_cache
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
