"""Chapter 9 citation fixes (December 4, 2026). R = list of (find, replace)."""
ABBOUD24 = 'Abboud, S., Chaudhry, A. B., Taweh, O., & Pachankis, J. E. (2024). “There’s a lot of conflict between your queer identity and also your Muslim or Arab identity”: A qualitative exploration of the intersectional minority stressors of U.S.-born Arab sexual minority cisgender men. SSM: Qualitative Research in Health, 5, 100393. https://doi.org/10.1016/j.ssmqr.2024.100393'
BROWNSTONE = 'Brownstone, L. M., DeRieux, J., Kelly, D. A., Sumlin, L. J., & Gaudiani, J. L. (2021). Body mass index requirements for gender-affirming surgeries are not empirically based. Transgender Health, 6(3), 121–124. https://doi.org/10.1089/trgh.2020.0068'
CHAUDHRY = 'Chaudhry, A., Hebert-Beirne, J., Alessi, E. J., Khuzam, M. Z., Mitchell, U., Molina, Y., Wasfie, D., Fox, S., & Abboud, S. (2025). Barriers and facilitators to healthcare utilisation by Arab sexual minority women migrants in the USA. Culture, Health & Sexuality, 27(4), 495–510. https://doi.org/10.1080/13691058.2024.2384055'
HORVATH = 'Horvath, K. J., Iantaffi, A., Swinburne-Romine, R., & Bockting, W. (2014). A comparison of mental health, substance use, and sexual risk behaviors between rural and non-rural transgender persons. Journal of Homosexuality, 61(8), 1117–1130. https://doi.org/10.1080/00918369.2014.872502'
KATTARI17 = 'Kattari, S. K., Walls, N. E., & Speer, S. R. (2017). Differences in experiences of discrimination in accessing social services among transgender/gender nonconforming individuals by (dis)ability. Journal of Social Work in Disability & Rehabilitation, 16(2), 116–140. https://doi.org/10.1080/1536710X.2017.1299661'
MCCANDLESS = 'McCandless-Chapman, O., Ottaway, A., Stone, A. L., & Robinson, B. A. (2024). Latinx LGBTQ+ youth and grandparents: Intergenerational solidarity, precarious familismo, and cisnormativity. Journal of Marriage and Family, 86(3), 614–632. https://doi.org/10.1111/jomf.12979'
MULCAHY = 'Mulcahy, A., Streed, C. G., Jr., Wallisch, A. M., Batza, K., Kurth, N., Hall, J. P., & McMaughan, D. J. (2022). Gender identity, disability, and unmet healthcare needs among disabled people living in the community in the United States. International Journal of Environmental Research and Public Health, 19(5), 2588. https://doi.org/10.3390/ijerph19052588'
VDM = 'van der Miesen, A. I. R., Hurley, H., & de Vries, A. L. C. (2016). Gender dysphoria and autism spectrum disorder: A narrative review. International Review of Psychiatry, 28(1), 70–80. https://doi.org/10.3109/09540261.2015.1111199'
WARRIER = 'Warrier, V., Greenberg, D. M., Weir, E., Buckingham, C., Smith, P., Lai, M.-C., Allison, C., & Baron-Cohen, S. (2020). Elevated rates of autism, other neurodevelopmental and psychiatric diagnoses, and autistic traits in transgender and gender-diverse individuals. Nature Communications, 11, 3959. https://doi.org/10.1038/s41467-020-17794-1'
MALLORY = 'Mallory, C., Brown, T. N. T., & Conron, K. J. (2019). Conversion therapy and LGBT youth: Update. The Williams Institute, UCLA School of Law.'
R = [
 ('physical disability (Kattari et al., 2020)', 'physical disability (Kattari et al., 2017; Mulcahy et al., 2022)'),
 ('passing with thinness (Kattari et al., 2020)', 'passing with thinness (Brownstone et al., 2021)'),
 ('cost of visibility is higher (Kattari et al., 2020)', 'cost of visibility is higher (Horvath et al., 2014)'),
 ('(Domínguez et al., 2016)', '(McCandless-Chapman et al., 2024)'),
 ('fighting denials (Baker et al., 2021)', 'fighting denials (James et al., 2016)'),
 ('Alessi, E. J., Kahn', ABBOUD24 + '\nAlessi, E. J., Kahn'),
 ('Crenshaw, K. (1989)', BROWNSTONE + '\n' + CHAUDHRY + '\nCrenshaw, K. (1989)'),
 ('Domínguez, D. G., Bobele, M., Coppock, J., & Pena, E. (2016). LGBTQ relationally based positive psychology: An inclusive and systemic framework. Psychological Services, 12(2), 177–185. https://doi.org/10.1037/a0038824', ''),
 ('Human Rights Campaign Foundation. (2023)', HORVATH + '\nHuman Rights Campaign Foundation. (2023)'),
 ('Kattari, S. K., Walls, N. E., Whitfield, D. L., & Langenderfer-Magruder, L. (2020). Racial and ethnic differences in experiences of discrimination in accessing health services among transgender people in the United States. International Journal of Transgenderism, 16(2), 68–79. https://doi.org/10.1080/15532739.2015.1064336', KATTARI17),
 (MALLORY, MALLORY + '\n' + MCCANDLESS + '\n' + MULCAHY),
 ('van der Miesen, A. I. R., de Vries, A. L. C., Stensma, T. D., & Brockhus, L. A. (2016). Autism spectrum disorder and gender identity. In L. Mazzone & B. Vitiello (Eds.), Psychiatric symptoms and comorbidities in autism spectrum disorder (pp. 137–151). Springer. https://doi.org/10.1007/978-3-319-29695-1_10', VDM),
 ('White Hughto, J. M., Reisner, S. L., & Pachankis', WARRIER + '\nWhite Hughto, J. M., Reisner, S. L., & Pachankis'),
]
