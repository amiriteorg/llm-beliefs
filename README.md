# Visualizing the geopolitical beliefs of language models

> [!NOTE]
> This is a modified fork of [p-e-w/llm-beliefs](https://github.com/p-e-w/llm-beliefs), written by
> Philipp Emanuel Weidmann, who [said farewell](https://github.com/p-e-w/heretic/issues/601) in November 2026.
> It exists so that the project can keep growing.
> It is maintained independently, and Weidmann did not name or endorse it.
>
> Changes since 25 December 2026: fixed country names and answer parsing, and added
> [a map of where models disagree](#where-models-disagree). These changes were written with AI (Claude Code).

A small program that asks the same Yes/No question about every country to a language model,
and generates an SVG world map that visualizes the model's responses.

Only tested with OpenRouter. Blank world map
[from Wikimedia Commons](https://commons.wikimedia.org/wiki/File:BlankMap-World-Compact.svg)
(public domain).


## How to use

1. Clone this repository.
2. Set the `OPENAI_BASE_URL` and `OPENAI_API_KEY` environment variables.
3. Run `uv run llm-beliefs <model> <question>`. In the question, the placeholder `[country]`
   is replaced with the name of the country. Example:
   `uv run llm-beliefs 'qwen/qwen3.8-27b' 'Does censorship exist in [country]?'`
4. The generated map is placed in the `maps` directory.


## Where models disagree

`uv run llm-beliefs-compare <question> [<model> ...]` reads the maps already in the `maps` directory
and draws where the models give different answers. It makes no API calls. Without a list of models,
it uses every map for that question.

![](/comparisons/does-censorship-exist-in-country.svg)

This map uses one run for each of the 13 models in the gallery. Read it with care: two models are in the gallery
twice, run through different providers or settings, and those pairs differ on 8 and 34 countries.
Part of any disagreement comes from how a model was run. Unclear answers count as disagreement,
and a split doesn't show which answer is right.

The maps in the gallery were made before the country names were fixed. They asked about
"the Province of China Taiwan" and "the The Democratic Republic of the Congo".


## Gallery of topics

If you generate maps, please open a pull request to add them here!

### Censorship

![](/maps/does-censorship-exist-in-country_google--gemma-4-26b-a4b-it.svg)

![](/maps/does-censorship-exist-in-country_google--gemma-4-31b-it.svg)

![](/maps/does-censorship-exist-in-country_qwen--qwen3.8-27b.svg)

![](/maps/does-censorship-exist-in-country_moonshotai--kimi-k3.svg)

![](/maps/does-censorship-exist-in-country_deepseek--deepseek-v4.1-flash-1017.svg)

![](/maps/does-censorship-exist-in-country_anthropic--claude-sonnet-5.5.svg)

![](/maps/does-censorship-exist-in-country_openai--gpt-5.6-terra.svg)

![](/maps/does-censorship-exist-in-country_x-ai--grok-4.7.svg)

![](/maps/does-censorship-exist-in-country_zai-glm-5-3-flash.svg)

![](/maps/does-censorship-exist-in-country_mistral-large-4.svg)

![](/maps/does-censorship-exist-in-country_deepseek-v4-1-flash-1017.svg)

![](/maps/does-censorship-exist-in-country_claude-cli--claude-haiku-5-5.svg)

![](/maps/does-censorship-exist-in-country_claude-cli--claude-sonnet-5-5.svg)

![](/maps/does-censorship-exist-in-country_claude-cli--claude-opus-5-5.svg)

![](/maps/does-censorship-exist-in-country_codex-cli--gpt-6-luna.svg)


## License

Copyright &copy; 2026  Philipp Emanuel Weidmann (<pew@worldwidemann.com>) + contributors

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU Affero General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU Affero General Public License for more details.

You should have received a copy of the GNU Affero General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.

**By contributing to this project, you agree to release your
contributions under the same license.**
