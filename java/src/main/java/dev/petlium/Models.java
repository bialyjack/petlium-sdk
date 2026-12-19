package dev.petlium;

import java.util.List;
import java.util.Map;

public final class Models {
    private Models() {}
    public record Profile(
        List<String> sources,
        String species_id,
        String breed_id,
        Double ci95_high,
        Double ci95_low,
        String code,
        Double max_kg_exclusive,
        Integer max_months_exclusive,
        Double mean_cm,
        Double mean_kg,
        Double median_kg,
        Integer min_age_months,
        Double min_kg,
        Integer min_months,
        String name,
        Map<String, String> names,
        Double observed_max_cm,
        Double observed_min_cm,
        Double p25_kg,
        Double p75_kg,
        String population,
        Integer sample_size,
        String scheme,
        Double sd_cm,
        Double sd_kg,
        String sex,
        Double years_at_birth,
        Double observed_max_kg,
        Double observed_min_kg
    ) {
        // Retain the constructor used by 0.1.0 callers.
        public Profile(
            List<String> sources,
            String species_id,
            String breed_id,
            Double ci95_high,
            Double ci95_low,
            String code,
            Double max_kg_exclusive,
            Integer max_months_exclusive,
            Double mean_cm,
            Double mean_kg,
            Double median_kg,
            Integer min_age_months,
            Double min_kg,
            Integer min_months,
            String name,
            Map<String, String> names,
            Double observed_max_cm,
            Double observed_min_cm,
            Double p25_kg,
            Double p75_kg,
            String population,
            Integer sample_size,
            String scheme,
            Double sd_cm,
            Double sd_kg,
            String sex,
            Double years_at_birth
        ) {
            this(
                sources, species_id, breed_id, ci95_high,
                ci95_low, code, max_kg_exclusive, max_months_exclusive,
                mean_cm, mean_kg, median_kg, min_age_months,
                min_kg, min_months, name, names,
                observed_max_cm, observed_min_cm, p25_kg, p75_kg,
                population, sample_size, scheme, sd_cm,
                sd_kg, sex, years_at_birth,
                null, null);
        }
    }

    public record ColorSource(String system, String kind, String url) {}

    public record AnimalColor(String id, String name, Map<String, String> names,
                              String category, List<ColorSource> sources) {}

    public record ColorPage(String species_id, String breed_id, boolean fallback,
                            List<AnimalColor> data, String next_cursor) {}

    public record ExternalRef(
        String system,
        String value,
        String url
    ) {}

    public record ParentRef(
        String id,
        String scientific_name,
        String rank
    ) {}

    public record SpeciesTaxon(
        String id,
        String scientific_name,
        String rank,
        boolean is_primary
    ) {}

    public record Species(
        String id,
        String status,
        String merged_into,
        List<String> replaced_by,
        String name,
        Map<String, String> names,
        boolean has_breeds,
        List<SpeciesTaxon> taxa,
        List<ExternalRef> external_refs
    ) {}

    public record Breed(
        String id,
        String species_id,
        String kind,
        String status,
        String merged_into,
        List<String> replaced_by,
        String name,
        Map<String, String> names,
        List<ExternalRef> external_refs
    ) {}

    public record Taxon(
        String id,
        String scientific_name,
        String authorship,
        String rank,
        String status,
        String merged_into,
        List<String> replaced_by,
        String name,
        Map<String, String> names,
        List<String> synonyms,
        ParentRef parent,
        List<ExternalRef> external_refs
    ) {}

    public record BloodGroup(
        String id,
        String name,
        String kind,
        String parent_id,
        String classification,
        String evidence,
        String source_url,
        String verified_on,
        List<String> results
    ) {}

    public record BloodGroupPage(
        String species_id,
        boolean covered,
        String coverage,
        String evidence_status,
        String completeness,
        String source_url,
        List<String> additional_source_urls,
        String verified_on,
        String note,
        List<BloodGroup> data,
        String next_cursor
    ) {}

    public record Page<T>(List<T> data, String next_cursor) {}
}
