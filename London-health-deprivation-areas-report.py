import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Data Analysis Assessment 1:  
    # Identifying London areas for health intervention
    ## Catriona Forrest
    """)


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    import geopandas as gpd
    import seaborn as sns
    import plotly.express as px

    return gpd, mo, pd, px, sns


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Objective

    A London-based health charity wants to identify areas in London where their resources and interventions are the most needed.

    This analysis identifies the most health-deprived London boroughs, and smaller areas (LSOAs) within the most deprived borough to target.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## [Jump to results](#results) ⬇️
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Datasets
    This analysis uses the English indices of deprivation 2025 by the UK Government, sourced via https://deprivation.communities.gov.uk
    It was downloaded as a subset of the data to include health and overall deprivation for local authorities in England, then with the same markers for their LSOAs

    LSOAs (Lower layer super output area) are small areas that contain between 400 and 1,200 households, typically representing 1,000 - 3,000 people, defined by the Office of National Statistics (ONS). This data uses 2021 LSOAs. For details https://www.ons.gov.uk/methodology/geography/ukgeographies/censusgeographies/census2021geographies

    The LSOAs map uses the Statistical GIS Boundary Files from Greater London Authority via the London Data Store "statistical-lsoa2021-boundaries-london-borough.zip" https://data.london.gov.uk/dataset/statistical-gis-boundary-files-for-london-20od9
    """)


@app.cell
def _(gpd, pd):
    df_all_LA =pd.read_csv("Data/all-local-auth-IMD-health.csv")
    df_LSOA =pd.read_csv("Data/Hackney-LSOA.csv")
    lsoas_map = gpd.read_file("Data/hackney-LSOA-shape/Hackney.shp")
    return df_LSOA, df_all_LA, lsoas_map


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Method (ETL) - preparing the data
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    I loaded the data for all Local Authorities in England. The columns given were LA Code, name, IMD and Health Deprivation and Disability Rank (HDDR). These were the unedited columns given when selecting IMD and health from the original dataset). There were no null values to clean and 296 entries.

    I chose to include IMD (Index of Multiple Deprivation) rank as a context variable to create a sense-check against the single Health Deprivation and Disability Rank. The link between poor health and socio-economic factors has been well established. https://fingertips.phe.org.uk/profile/wider-determinants

    If there is low health deprivation but high general deprivation, or vice versa, this would flag up a mismatch that warrents investigation when considering the most health-inpoverished borough to target. Additionally it can help aid decision making where health deprivation may be similar by rank but more deprived by IMD in different areas.

    IMD is directly linked to HDDR. It combines: Income Deprivation: 22.5%, Employment Deprivation: 22.5%, Health and Disability Deprivation: 13.5%, Education, Skills and Training Deprivation: 13.5%, Crime Deprivation: 9.3%, Barriers to Housing and Services Deprivation: 9.3% and Living Environment Deprivation: 9.3%. Sourc: https://deprivation.communities.gov.uk/glossary#iod
    """)


@app.cell
def _(df_all_LA):
    df_all_LA


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    I created a new dataframe that contained only London boroughs, which all start with the LA code E09. I sorted results by health deprivation first and IMD second. It contains 33 entries, including the City of London, which is not technically a London borough but is within London and included in the data as a Local Authority.
    """)


@app.cell
def _(df_all_LA):
    df_Lon_LA = df_all_LA[df_all_LA["Local Authority District code (2024)"].str.startswith("E09")].reset_index(drop=True)
    df_Lon_LA = df_Lon_LA.sort_values("Health Deprivation and Disability Rank").reset_index(drop=True)
    df_Lon_LA
    return (df_Lon_LA,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    I used this to identify the most health-deprived boroughs. Next I aimed to explore boroughs on a more local level - LSOAs.

    I downloaded a new dataset for the local authority of Hackney only, including LSOAs this time, as well as IMD and Health Deprivation and Disability Rank as before. It contains 149 LSOAs and their identification codes, with no null values.
    """)


@app.cell
def _(df_LSOA):
    df_LSOA


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    I dropped the Local Authority code and name as they were not needed and sorted values by Health Deprivation and Disability Ranking to find the five most health-deprived LSOAs in Hackney.
    """)


@app.cell
def _(df_LSOA):
    df_LSOA_clean = df_LSOA.drop(["Local Authority District code (2024)", "Local Authority District name (2024)"], axis=1).sort_values("Health Deprivation and Disability Rank").reset_index(drop=True)
    df_LSOA_clean
    return (df_LSOA_clean,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    I use .describe() on this dataset to identify the median and max in order to create more context for the analysis.
    """)


@app.cell
def _(df_LSOA_clean):
    df_LSOA_clean.describe()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    After identifying appropriate LSOAS for health intervention, I move to the shape file (Hackney.shp) in order to create a visual map of these areas, which relies on cordinates, as seen under the geometry heading. The other files needed for this can be found on the github under data > Hackney-LSOA-shape folder.
    """)


@app.cell
def _(lsoas_map):
    lsoas_map


@app.cell
def _(lsoas_map):
    lsoas_map.explore(tooltip=["lsoa21nm"])


@app.cell(hide_code=True)
def results(mo):
    mo.md(r"""
    ## Results

    # 1. Hackney is the most health-deprived borough in London
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Hackney is the most health deprived London borough, with a Health Deprivation and Disability Rank of 32 (of 295 total Local Authorities in England).

    This is twice the deprivation ranking of the next two London boroughs, Islington and Tower Hamlets, at 64 and 65 respectively.
    """)


@app.cell
def _(df_Lon_LA, px):
    fig6 = px.bar(df_Lon_LA, x="Health Deprivation and Disability Rank", y="Local Authority District name (2024)", color="Index of Multiple Deprivation (IMD) Rank",height=20 * len(df_Lon_LA), opacity=0.75)
    fig6.update_yaxes(autorange="reversed")


@app.cell
def _(df_Lon_LA, px):
    fig = px.histogram(df_Lon_LA, x="Health Deprivation and Disability Rank", color="Local Authority District name (2024)", opacity=0.75)
    fig


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Put in context with their IMD rank, Hackney has an IMD rank of 10, whereas Tower Hamlets has twice that at 20, and Islington almost four times that at 39.

    The next most health-deprived borough is Barking and Dagenham at 77, with an IMD of 9 - 1 less than Hackney.
    """)


@app.cell
def _(df_Lon_LA, px):
    fig6_head = px.bar(df_Lon_LA.head(5), x="Health Deprivation and Disability Rank", y="Local Authority District name (2024)", color="Index of Multiple Deprivation (IMD) Rank", opacity=0.75)
    fig6_head.update_yaxes(autorange="reversed")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    As there is such a large difference between the most health deprived borough and the second, third and fourth deprived boroughs, backed up by almost the lowest IMD, Hackney is recommended as the target borough for health intervention.

    If an alternative was required, Tower Hamlets might be considered more appropriate than Islington, as despite having 65 versus 64 Health Deprivation ranking, Tower Hamlets has almost twice the overall deprivation ranking next to Islington.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. Health deprivation varies widely within the boundaries of Hackney
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Hackney is not monolith. As the charts below show, although LSOAs cluster towards lower HDDR and IMD there are still many LSOAs ranked as much more affluent within the borough.
    """)


@app.cell
def _(df_LSOA_clean, sns):
    # LSOAs IN HACKNEY
    sns.set_theme(style="whitegrid")
    sns.histplot(data=df_LSOA_clean[["Health Deprivation and Disability Rank","Index of Multiple Deprivation (IMD) Rank"]])


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    LSOAs blocked by area
    """)


@app.cell
def _(df_LSOA_clean, px):
    fig10 = px.histogram(df_LSOA_clean, x="Health Deprivation and Disability Rank", color="LSOA name (2021)",opacity=0.75)
    fig10


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The lowest LSOAs all have HDDR rankings of below 2k (<1,878), whereas the median sits at over 8k (8,326). Although classed as an outlier, the highest within the borough extends to as much as 30k.
    """)


@app.cell
def _(df_LSOA_clean):
    df_LSOA_clean.describe()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. Therefore we recommend targeting these specific LSOAs within Hackney
    """)


@app.cell
def _(df_LSOA_clean, px):
    fig7_head = px.bar(df_LSOA_clean.head(5), x="Health Deprivation and Disability Rank", y="LSOA name (2021)", color="Index of Multiple Deprivation (IMD) Rank", opacity=0.75)
    fig7_head.update_yaxes(autorange="reversed")


@app.cell
def _(df_LSOA_clean):
    df_LSOA_clean.head(5)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    We can see above that the top three most deprived LSOAs by health deprivation and disability rank (1,120, 1440, 1,817, all 1 decile) are Hackney 023C, 017D and 019A respectively.


    Whilst 017D is second in health, it is has almost twice the ranking of overall IMD deprivation at 2,609 versus 5,767 for 023C, sitting at 1 IMD deprivation whilst 023C sits at 2.

    For this reason I would recommend **017D** as the ideal spot for health interventions as a first choice despite having a slightly higher HDDR. Hackney 004C which has less than half the IMD of 017D (890) whilst only a little worse HDDR than 019A at 1858 may also be worth considering.
    """)


@app.cell
def _(lsoas_map):
    lsoas_map.explore(
            tooltip=["lsoa21nm"],
            color=["crimson" if name in ["Hackney 017D", "Hackney 023C","Hackney 019A", "Hackney 004C", "Hackney 018B"] else "grey"
                   for name in lsoas_map["lsoa21nm"]],)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    However all three of the top are close to one another, the first two in Hackney Central and the third in Homerton. The fifth one worth considering is further away, in Stamford Hill. The Homerton LSOA covers Homerton Hospital, which may or may not be helpful for the intervention. There's a significant jump between the first 12 LSOAs in the HDDD and the rest of the borough, so these 8 other areas could also be worth exploring.

    Conversely below some of the most deprived LSOASs overall have HDDR as high as 4 (0001A, IMDR 1,212, Stamford Hill), HDDR 12k. The top ten most deprived by IMDR range from 1-4 - only two have 1. So I have lead with health indicators with reference to overall IMD for context, rather than placing them equally.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Next steps and limitations

    This analysis uses an up to date (2025) and reliable data source for its analysis, but it could be extended to include other data sources.

    The analysis could look more in depth at the IMD markers that make up the baseline IMD. It could consider other LSOAs with regards to HDDR in the context of key health deprived boroughs or London-wide.

    It assesses health deprivation in general, but not the specific health challenges that are facing Hackney, and the gaps it faces. Further analysis into this area would be useful.

    As well as health specific knowledge, local specific knowledge with regards to services and context would be important to learn. What services already exist? Are their barriers to local population, such as language barriers, to access healthcare?

    This would be especially important if going ahead with the targeted areas. For example one area has a hospital and other outreach services - this could be helpful or distract depending on the intervention.

    Further analysis from this report could include the creation of a LSOA Hackney specific health deprivation map to aid in LSOA targeting if key LSOAs are not appropriate.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## AI use

    Researcher used AI to help identify relevant and trustworthy datasets to explore health inequality in London.

    Researcher wanted to illustrate LSOA areas and used AI to identify and work with the geopandas module and locate shape files as a necessary tool to map the LSOAs.

    Researcher used AI to provide suggestions for structuring the report.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Appendix
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### London Boroughs compared with other LAs in England
    """)


@app.cell
def _(df_Lon_LA, sns):
    # LONDON BOROUGHS
    sns.set_theme(style="whitegrid")
    sns.histplot(data=df_Lon_LA[["Health Deprivation and Disability Rank","Index of Multiple Deprivation (IMD) Rank"]])


@app.cell
def _(df_Lon_LA, sns):
    sns.set_theme(style="whitegrid")
    sns.boxplot(data=df_Lon_LA)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Further charts for Hackney LSOAs
    """)


@app.cell
def _(df_LSOA_clean, sns):
    sns.boxplot(data=df_LSOA_clean, x="Health Deprivation and Disability Rank")


@app.cell
def _(df_LSOA_clean, sns):
    sns.boxplot(data=df_LSOA_clean, x="Index of Multiple Deprivation (IMD) Rank")


if __name__ == "__main__":
    app.run()
