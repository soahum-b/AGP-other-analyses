# Ordinal scales - codebook

Generated from `ordinal_scales.csv`; edit the CSV, not this file. Applied by step 13, which adds a
`<variable>_code` column next to each variable below. Conventions: **0 = none / never / lowest**, higher
= more (more often, more recent, larger band). Missing answers stay blank - never a number.

70 variables. Two shared scales cover 45 of them; the rest are listed individually.

## Frequency scale 1 (Never / Rarely (less than once/week) / Occasionally / Regularly / Daily)

| code | answer |
|---|---|
| 0 | Never |
| 1 | Rarely (less than once/week) |
| 2 | Occasionally (1-2 times/week) |
| 3 | Regularly (3-5 times/week) |
| 4 | Daily |

Applies to 23 variables: `beet_frequency`, `fermented_plant_frequency`, `frozen_dessert_frequency`, `fruit_frequency`, `high_fat_red_meat_frequency`, `homecooked_meals_frequency`, `meat_eggs_frequency`, `milk_cheese_frequency`, `milk_substitute_frequency`, `olive_oil`, `one_liter_of_water_a_day_frequency`, `plant_protein_frequency`, `poultry_frequency`, `prepared_meals_frequency`, `ready_to_eat_meals_frequency`, `red_meat_frequency`, `salted_snacks_frequency`, `seafood_frequency`, `sugar_sweetened_drink_frequency`, `sugary_sweets_frequency`, `vegetable_frequency`, `whole_eggs`, `whole_grain_frequency`

## Frequency scale 2 (Never / Rarely (a few times/month) / Occasionally / Regularly / Daily)

| code | answer |
|---|---|
| 0 | Never |
| 1 | Rarely (a few times/month) |
| 2 | Occasionally (1-2 times/week) |
| 3 | Regularly (3-5 times/week) |
| 4 | Daily |

Applies to 22 variables: `alcohol_frequency`, `artificial_sweeteners`, `artificial_sweeteners_food`, `cosmetics_frequency`, `exercise_frequency`, `fermented_frequency`, `flossing_frequency`, `gardening`, `oils_frequency_animal`, `oils_frequency_margarine`, `oils_frequency_other`, `oils_frequency_oxalate`, `oils_frequency_soy`, `oils_frequency_vegetable`, `pool_frequency`, `probiotic_frequency`, `smoking_frequency`, `teethbrushing_frequency`, `vitamin_b_supplement_frequency`, `vitamin_d_supplement_frequency`, `vivid_dreams`, `weekly_fiber_fortified_foods`

## Single variables

### age_cat
*ordered bands (higher = more / larger)* - code 0 means: lowest band: baby

| code | answer |
|---|---|
| 0 | baby |
| 1 | child |
| 2 | teen |
| 3 | 20s |
| 4 | 30s |
| 5 | 40s |
| 6 | 50s |
| 7 | 60s |
| 8 | 70+ |

### antibiotic_history
*recency (higher = more recent)* - code 0 means: none in the past year / more than a year ago

| code | answer |
|---|---|
| 0 | I have not taken antibiotics in the past year. |
| 1 | Year |
| 2 | 6 months |
| 3 | Month |
| 4 | Week |

### bmi_cat
*ordered bands (higher = more / larger)* - code 0 means: lowest band: Underweight

| code | answer |
|---|---|
| 0 | Underweight |
| 1 | Normal |
| 2 | Overweight |
| 3 | Obese |

### bowel_movement_frequency
*ordered bands (higher = more / larger)* - code 0 means: lowest band: Less than one

| code | answer |
|---|---|
| 0 | Less than one |
| 1 | One |
| 2 | Two |
| 3 | Three |
| 4 | Four |
| 5 | Five or more |

### fermented_foods_start
*ordered bands (higher = more / larger)* - code 0 means: lowest band: I do not eat fermented foods

| code | answer |
|---|---|
| 0 | I do not eat fermented foods |
| 1 | Within the last year |
| 2 | Within the last 5 years |
| 3 | Within the last 10 years |
| 4 | More than 10 years ago |
| 5 | Since infancy/childhood |

### flu_vaccine_date
*recency (higher = more recent)* - code 0 means: none in the past year / more than a year ago

| code | answer |
|---|---|
| 0 | I have not gotten the flu vaccine in the past year. |
| 1 | Year |
| 2 | 6 months |
| 3 | Month |
| 4 | Week |

### freq_abdominal_bloating
*frequency (higher = more often)* - code 0 means: never

| code | answer |
|---|---|
| 0 | Never |
| 1 | Once per week |
| 2 | 2-3 days per week |
| 3 | 4-6 days per week |
| 4 | Daily |

### freq_abdominal_pain
*frequency (higher = more often)* - code 0 means: never

| code | answer |
|---|---|
| 0 | Never |
| 1 | Once per week |
| 2 | 2-3 days per week |
| 3 | 4-6 days per week |
| 4 | Daily |

### freq_fiber_supplement
*frequency (higher = more often)* - code 0 means: never / does not apply (from companion column)

| code | answer |
|---|---|
| 0 | (0 filled from fiber_supplement_types_i_do_not_take_fiber_supplements = true) |
| 1 | Rarely (a few times/month) |
| 2 | Occasionally (1-2 times/week) |
| 3 | Regularly (3-5 times/week) |
| 4 | Daily |

Code 0 is not an answer option of this question; it is assigned when `fiber_supplement_types_i_do_not_take_fiber_supplements` = `true`.

### freq_flatulence
*frequency (higher = more often)* - code 0 means: never

| code | answer |
|---|---|
| 0 | Never |
| 1 | Once per week |
| 2 | 2-3 days per week |
| 3 | 4-6 days per week |
| 4 | Daily |

### freq_migraines
*frequency (higher = more often)* - code 0 means: never / does not apply (from companion column)

| code | answer |
|---|---|
| 0 | (0 filled from migraine = I do not have this condition) |
| 1 | A few times a year |
| 2 | Monthly |
| 3 | Weekly |
| 4 | Daily |

Code 0 is not an answer option of this question; it is assigned when `migraine` = `I do not have this condition`.

### freq_rumbling_stomach
*frequency (higher = more often)* - code 0 means: never

| code | answer |
|---|---|
| 0 | Never |
| 1 | Once per week |
| 2 | 2-3 days per week |
| 3 | 4-6 days per week |
| 4 | Daily |

### last_move
*recency (higher = more recent)* - code 0 means: none in the past year / more than a year ago

| code | answer |
|---|---|
| 0 | I have lived in my current state of residence for more than a year. |
| 1 | Within the past year |
| 2 | Within the past 6 months |
| 3 | Within the past 3 months |
| 4 | Within the past month |

### last_travel
*recency (higher = more recent)* - code 0 means: none in the past year / more than a year ago

| code | answer |
|---|---|
| 0 | I have not been outside of my country of residence in the past year. |
| 1 | 1 year |
| 2 | 6 months |
| 3 | 3 months |
| 4 | Month |

### level_of_education
*ordered bands (higher = more / larger)* - code 0 means: lowest band: Did not complete high school

| code | answer |
|---|---|
| 0 | Did not complete high school |
| 1 | High School or GED equilivant |
| 2 | Some college or technical school |
| 3 | Associate's degree |
| 4 | Bachelor's degree |
| 5 | Some graduate school or professional |
| 6 | Graduate or Professional degree |

### meal_count
*ordered bands (higher = more / larger)* - code 0 means: lowest band: 0

| code | answer |
|---|---|
| 0 | 0 |
| 1 | 1 |
| 2 | 2 |
| 3 | 3 |
| 4 | 4 |
| 5 | More than 4 |

### roommates
*ordered bands (higher = more / larger)* - code 0 means: lowest band: One

| code | answer |
|---|---|
| 0 | One |
| 1 | Two |
| 2 | Three |
| 3 | More than three |

### sleep_duration
*ordered bands (higher = more / larger)* - code 0 means: lowest band: Less than 5 hours

| code | answer |
|---|---|
| 0 | Less than 5 hours |
| 1 | 5-6 hours |
| 2 | 6-7 hours |
| 3 | 7-8 hours |
| 4 | 8 or more hours |

### sleep_medication_past_month
*ordered bands (higher = more / larger)* - code 0 means: lowest band: I have never taken medicine to help me sleep

| code | answer |
|---|---|
| 0 | I have never taken medicine to help me sleep |
| 1 | Not during the past month |
| 2 | Less than once a week |
| 3 | Once or twice a week |
| 4 | Three or more times a week |

### snack_count
*ordered bands (higher = more / larger)* - code 0 means: lowest band: 0

| code | answer |
|---|---|
| 0 | 0 |
| 1 | 1 |
| 2 | 2 |
| 3 | 3 |
| 4 | 4 |
| 5 | More than 4 |

### team_activities
*frequency (higher = more often)* - code 0 means: never

| code | answer |
|---|---|
| 0 | Never |
| 1 | Few times/year |
| 2 | Rarely (a few times/month) |
| 3 | Occasionally (1-2 times/week) |
| 4 | Regularly (3-5 times/week) |

### teethbrushing_frequency_v2
*frequency (higher = more often)* - code 0 means: never

| code | answer |
|---|---|
| 0 | Never |
| 1 | Once a day |
| 2 | 2 times a day |
| 3 | More than 2 times a day |

### types_of_plants
*ordered bands (higher = more / larger)* - code 0 means: lowest band: Less than 5

| code | answer |
|---|---|
| 0 | Less than 5 |
| 1 | 6 to 10 |
| 2 | 11 to 20 |
| 3 | 21 to 30 |
| 4 | More than 30 |

### urbanization_level
*ordered bands (higher = more / larger)* - code 0 means: lowest band: Isolated house/farm (population is less than 100)

| code | answer |
|---|---|
| 0 | Isolated house/farm (population is less than 100) |
| 1 | Small town or village (population is more than 100 and less than 1,000) |
| 2 | Town (population is more than 1,000 and less than 100,000) |
| 3 | City (population is more than 100,000 and less than 1 million) |
| 4 | Metropolis (population is more than 1 million) |

### weight_change
*ordered bands (higher = more / larger)* - code 0 means: lowest band: Decreased more than 10 pounds

| code | answer |
|---|---|
| 0 | Decreased more than 10 pounds |
| 1 | Remained stable |
| 2 | Increased more than 10 pounds |
