# Petlium for Ruby

Add `gem "petlium", "0.2.0"` to your Gemfile and run `bundle install`.

```ruby
require "petlium"

client = Petlium::Client.new
page = client.list_species(q: "dog", lang: "pl", limit: 5)
page["data"].each { |species| puts species.values_at("id", "name") }
```

The SDK connects to `https://api.petlium.dev` by default. No API key is required. Optionally set `PETLIUM_API_KEY` on your server to track usage under your partner account. Only override `PETLIUM_API_URL` with a trusted origin.

For regional labels, pass a tag such as `pt-BR` in `lang`. See [localized names and fallback](https://github.com/bialyjack/petlium-sdk#localized-names).
