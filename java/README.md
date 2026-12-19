# Petlium for Java

With JDK 17+, add this dependency from Maven Central to your application's Maven project.

```xml
<dependency>
  <groupId>dev.petlium</groupId>
  <artifactId>petlium</artifactId>
  <version>0.2.0</version>
</dependency>
```

```java
import dev.petlium.Client;
import java.util.Map;

class Search {
    public static void main(String[] args) throws Exception {
        var client = new Client();
        var page = client.listSpecies(Map.of("q", "dog", "lang", "pl", "limit", "5"));
        for (var species : page.data()) {
            System.out.println(species.id() + " " + species.name());
        }
    }
}
```

The SDK connects to `https://api.petlium.dev` by default. No API key is required. Optionally set `PETLIUM_API_KEY` on your server to track usage under your partner account. Only override `PETLIUM_API_URL` with a trusted origin.

For regional labels, pass a tag such as `pt-BR` in `lang`. See [localized names and fallback](https://github.com/bialyjack/petlium-sdk#localized-names).
