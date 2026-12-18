.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1990 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1990 demo
grafico:
	./bin/ara1990 grafico assets/grafico.svg
serve:
	./bin/ara1990 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1990 grafico /tmp/ara1990-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1990-grafico-check.svg
	./bin/ara1990 demo > /dev/null
	./bin/ara1990 picnic exemplo/picnic.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
