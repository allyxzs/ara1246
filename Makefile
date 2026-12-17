.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src bin/ara1246
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1246 demo
grafico:
	./bin/ara1246 grafico assets/grafico.svg
serve:
	./bin/ara1246 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1246 grafico /tmp/ara1246-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1246-grafico-check.svg
	./bin/ara1246 demo > /dev/null
	./bin/ara1246 diagnose exemplo/fornecedores.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
