# Sources

> **Note:** Claude modified the Markdown in this file to make the page look
> better, without changing any of Rolland's text.

## Think first

Fill in each blank yourself, in plain words, before you look at the
request. Your agent leaves this section alone.

Section 2, the Census API. The request must name:

Based on the URL listed in section 2 of README.md:
	https://api.census.gov/data/2024/acs/acs5    	which dataset and year
	?get=NAME,B19013_001E                      		which fields
	&for=county:*&in=state:06                  		which places
	&key=KEY                                   		who is asking
- the dataset and year: The American Community Survey 5-Year Data (2020-2024) 
- the fields: B19013_001E = Median Household Income in the Past 12 Months (in 2024 Inflation-Adjusted Dollars)
- the places: counties in California (in state 06)
- who is asking: I'm asking, it's my key

However, your prompt to Claude also mentions "total population" and that was added to the request address:
https://api.census.gov/data/2024/acs/acs5?get=NAME,B01003_001E,B19013_001E&for=county:*&in=state:06&key=KEY
	Dataset and year: 	The American Community Survey (ACS) 5-year data (2020-2024)
	Fields:		Name for all counties in California, total population, median household income in past 12 months
	Places:		All counties in California
	Key:		I'm asking; my key

Section 3, the USAFacts connector. You expect the request to name:

- the source: Bureau of Labor Statistics
- the places: California
- the years: last 24 months

## Template

Leave this template as it is. Each source note is a copy of it, added
under "Source notes".

1. Which method did the pull use?
2. What is the source, its URL, the date, and the exact request that
   would repeat the pull?
3. Why did this method fit this data?
4. Did the rows pass through your agent on the way to the file?
5. What did you compare to check the data, and what were the two
   values?

## Source notes

### CENSUS:

#### 1. Which method did the pull use?

It used GET, i.e., a browser-type call to an API site done through a python program.

> **[Added by Claude, 2026-12-19. Rolland's answer above was already here.
> This is an addition; nothing of theirs was changed or deleted.]**
>
> The Census Data API, called from a Python script
> (`workshop-03/pulls/census_counties.py`).

#### 2. What is the source, its URL, the date, and the exact request that would repeat the pull?

- **The Source:** The United States Census Bureau API
- **The URL:** `https://api.census.gov/data/2024/acs/acs5?get=NAME,B01003_001E,B19013_001E&for=county:*&in=state:06&key=KEY`

> **[Added by Claude, 2026-12-19. Rolland's answer above was already here.
> This is an addition; nothing of theirs was changed or deleted.]**
>
> - **Source:** U.S. Census Bureau, American Community Survey 5-year
>   estimates, 2020-2024. Tables B01003 (total population) and B19013
>   (median household income, in 2024 dollars).
> - **URL:** https://api.census.gov/data/2024/acs/acs5
> - **Date pulled:** 2026-12-19
> - **Exact request**, with the key replaced by KEY:
>   `https://api.census.gov/data/2024/acs/acs5?get=NAME,B01003_001E,B19013_001E&for=county:*&in=state:06&key=KEY`
> - **To repeat it**, from the main project folder:
>   `.venv/Scripts/python workshop-03/pulls/census_counties.py`
> - **Saved to:** `workshop-03/data/census_counties.csv` (58 counties)

#### 3. Why did this method fit this data?

The United States Census Bureau has an API and I obtained a key

#### 4. Did the rows pass through your agent on the way to the file?

No, they did not.

However, the agent did look at a couple of rows to confirm it was accurate - potential problem to prompt against if AI is not allowed.

#### 5. What did you compare to check the data, and what were the two values?

**LA County Population** - <https://data.census.gov/table?q=B01003:+Total+Population&g=050XX00US06037>

| Los Angeles County, California |  |
| --- | ---: |
| Estimate | 9808667 |

**LA County Median Household Income** -

| Los Angeles County, California |  |
| --- | ---: |
| Estimate | 90112 |

**Per the downloaded data:**

| year | county_name | total_population | median_household_income | state_fips | county_fips |
| --- | --- | ---: | ---: | --- | --- |
| 2024 | Los Angeles County, California | 9808667 | 90112 | 06 | 037 |

**LA County Population and Median Household Income matches**

Checked the first 5 counties for both median household income and total population through data.census.gov:

| Median household |  |
| --- | ---: |
| Alameda County: | 129,367 |
| Alpine County: | 105,521 |
| Amador County: | 88,044 |
| Butte County: | 67,928 |
| Calaveras County: | 78,647 |

| Total Population: |  |
| --- | ---: |
| Alameda County: | 1,649,473 |
| Alpine County: | 1,616 |
| Amador County: | 41,428 |
| Butte County: | 207,929 |
| Calaveras County: | 46,248 |

Those match the csv pulled through python and the API:

```
2024,"Alameda County, California",1649473,129367,06,001
2024,"Alpine County, California",1616,105521,06,003
2024,"Amador County, California",41428,88044,06,005
2024,"Butte County, California",207929,67928,06,007
2024,"Calaveras County, California",46248,78647,06,009
```

---

### USAFACTS:

#### 1. Which method did the pull use?

MCP Connector

> **[Added by Claude, 2026-12-19. Rolland's answer above was already here.
> This is an addition; nothing of theirs was changed or deleted.]**
>
> The USAFacts connector (an MCP connector), using its Bureau of Labor
> Statistics source.

#### 2. What is the source, its URL, the date, and the exact request that would repeat the pull?

Bureau of Labor Statistics, https://data.bls.gov/timeseries/LASST060000000000003?years_option=specific_years&from_year=2024&to_year=2026

> **[Added by Claude, 2026-12-19. Rolland's answer above was already here.
> This is an addition; nothing of theirs was changed or deleted.]**
>
> - **Updated 2026-12-19:** this pull replaced an earlier one that covered
>   California only. The California values did not change.
> - **Source:** U.S. Bureau of Labor Statistics. Both series are
>   seasonally adjusted.
>   - California: series LASST060000000000003, "Unemployment Rate:
>     California (S)", from Local Area Unemployment Statistics.
>   - United States: series LNS14000000, "(Seas) Unemployment Rate", from
>     Labor Force Statistics from the Current Population Survey.
> - **URL** (from the connector's citation, covers both series):
>   https://data.bls.gov/pdq/SurveyOutputServlet?series_id=LASST060000000000003&series_id=LNS14000000&years_option=specific_years&from_year=2024&to_year=2026
> - **Date pulled:** 2026-12-19 (the connector's citation says 2026-12-20)
> - **Exact request**, sent through the connector:
>
>   ```
>   source_id: bls
>   tool_name: getSeriesData
>   arguments: {"seriesid": ["LASST060000000000003", "LNS14000000"],
>               "startyear": "2024", "endyear": "2026",
>               "catalog": true}
>   ```
>
> - The request returns whole years (35 months for each place). Only the
>   newest 24 were kept: December 2024 to November 2026.
> - **No value:** October 2025, for both places. BLS note: "Data
>   unavailable due to the 2025 lapse in appropriations." California's
>   November 2026 value is marked preliminary.
> - **Saved to:** `workshop-03/data/usafacts_unemployment.csv` (48 rows, 24
>   for each place). The `place` column says which place a row is for. The
>   `seasonally_adjusted` column was added to every row; BLS states it once
>   for each series.

#### 3. Why did this method fit this data?

Because I didn't know which specific source to use only that I wanted to use USAFacts, so had Claude use the AI MCP for USAFacts

#### 4. Did the rows pass through your agent on the way to the file?

Yes, it did - if this was data that we were told AI cannot see, we'd need a different option

#### 5. What did you compare to check the data, and what were the two values?

The data at https://data.bls.gov/timeseries/LASST060000000000003?years_option=specific_years&from_year=2024&to_year=2026 shows COMPARED to the downloaded csv

| ON THE WEB PAGE |  |  | DOWNLOADED CSV FILE |  |  |
| --- | --- | ---: | --- | ---: | ---: |
| 2024 | Dec | 5.4 | 2024 | 12 | 5.4 |
| 2025 | Jan | 5.4 | 2025 | 1 | 5.4 |
| 2025 | Feb | 5.4 | 2025 | 2 | 5.4 |
| 2025 | Mar | 5.4 | 2025 | 3 | 5.4 |
| 2025 | Apr | 5.4 | 2025 | 4 | 5.4 |
| 2025 | May | 5.5 | 2025 | 5 | 5.5 |
| 2025 | Jun | 5.5 | 2025 | 6 | 5.5 |
| 2025 | Jul | 5.5 | 2025 | 7 | 5.5 |
| 2025 | Aug | 5.5 | 2025 | 8 | 5.5 |
| 2025 | Sep | 5.5 | 2025 | 9 | 5.5 |
| 2025 | Oct |  | 2025 | 10 |  |
| 2025 | Nov | 5.5 | 2025 | 11 | 5.5 |
| 2025 | Dec | 5.5 | 2025 | 12 | 5.5 |
| 2026 | Jan | 5.4 | 2026 | 1 | 5.4 |
| 2026 | Feb | 5.4 | 2026 | 2 | 5.4 |
| 2026 | Mar | 5.3 | 2026 | 3 | 5.3 |
| 2026 | Apr | 5.3 | 2026 | 4 | 5.3 |
| 2026 | May | 5.3 | 2026 | 5 | 5.3 |
| 2026 | Jun | 5.2 | 2026 | 6 | 5.2 |
| 2026 | Jul | 5.1 | 2026 | 7 | 5.1 |
| 2026 | Aug | 5.1 | 2026 | 8 | 5.1 |
| 2026 | Sep | 5.1 | 2026 | 9 | 5.1 |
| 2026 | Oct | 5 | 2026 | 10 | 5 |
| 2026 | Nov | 5.0 | 2026 | 11 | 5 |

**Data matches**

October 2025 has no value because of a government shut down during that time - the survey was never done for that month

---

### WIKIPEDIA:

#### 1. Which method did the pull use?

Firecrawl - scraping the web page

> **[Added by Claude, 2026-12-19. Rolland's answer above was already here.
> This is an addition; nothing of theirs was changed or deleted.]**
>
> Firecrawl, using its scrape tool (`firecrawl_scrape`). A Python script
> (`workshop-03/pulls/largest_companies.py`) then turned the saved copy
> into the CSV.

#### 2. What is the source, its URL, the date, and the exact request that would repeat the pull?

https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue#

Pulled 12/19/2026

> **[Added by Claude, 2026-12-19. Rolland's answer above was already here.
> This is an addition; nothing of theirs was changed or deleted.**
> - **Note on `objective`:** added to this request later, because it was
>   left out when the request was first written down. The wording is the
>   original, copied from the session log of the pull. Firecrawl requires
>   this field; it states the goal of the request, while the URL and
>   settings determine which page comes back.]
>
> - **Source:** Wikipedia, "List of largest companies in the United States
>   by revenue", first table (largest public companies). The page cites the
>   *Fortune* 500 list: 2025 ranking, mostly fiscal year 2024.
> - **URL:** https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue
> - **Date pulled:** 2026-12-19. The page can change, so a new scrape may
>   return different values.
> - **Exact request**, sent through Firecrawl (1 credit):
>
>   ```
>   tool: firecrawl_scrape
>   url: https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue
>   formats: ["markdown"]
>   maxAge: 0
>   objective: "Save the first table of largest US public companies by revenue as a CSV"
>   ```
>
> - **Copy of what the page said that day:** `workshop-03/data/largest_companies_scrape.json`
> - **To rebuild the CSV from that copy**, from the main project folder:
>   `.venv/Scripts/python workshop-03/pulls/largest_companies.py`
> - **Saved to:** `workshop-03/data/largest_companies.csv` (100 companies).
>   The page's up and down arrows were left out; declines keep their minus
>   sign.

#### 3. Why did this method fit this data?

Pulling from a small, static webpage works well with Firecrawl.

#### 4. Did the rows pass through your agent on the way to the file?

- Some rows yes, and then checked some rows. So this would have to be modified if AI not allowed to look at the data.
- Just an added note - since Firecrawl potentially costs money (once we're no longer students) I was able to download the data using the "Export to CSV" bookmarklet we got from Dr. Seal.
  - It could help for data AI not allowed to see.
  - The point of the workshop is to work with Claude - I'm only mentioning this for completeness.

#### 5. What did you compare to check the data, and what were the two values?

Checking top 5 and bottom 5 (Name, Revenue (USD millions), Revenue Growth, Employees)

| Wikipedia: |  |  |  |
| --- | ---: | ---: | ---: |
| Walmart | 680,985 | 5.1% | 2,100,000 |
| Amazon | 637,959 | 11.0% | 1,556,000 |
| United Health Group | 400,278 | 7.7% | 400,000 |
| Apple | 391,035 | 2.0% | 164,000 |
| CVS Health | 372,809 | 4.2% | 259,500 |
| ... |  |  |  |
| General Dynamics | 47,716 | 12.9% | 117,000 |
| Coca-cola | 47,061 | 2.9% | 69,700 |
| TIAA | 46,946 | 2.6% | 15,623 |
| Travelers | 46,423 | 12.2% | 34,000 |
| Eli Lilly | 45,043 | 32.0% | 47,000 |

| Firecrawl: |  |  |  |  |
| --- | --- | ---: | ---: | ---: |
| Walmart | Retail | 680,985 | 5.10% | 2,100,000 |
| Amazon | Retail and cloud computing | 637,959 | 11.00% | 1,556,000 |
| UnitedHealth Group | Healthcare | 400,278 | 7.70% | 400,000 |
| Apple | Technology | 391,035 | 2.00% | 164,000 |
| CVS Health | Healthcare | 372,809 | 4.20% | 259,500 |
| ... |  |  |  |  |
| General Dynamics | Aerospace and defense | 47,716 | 12.90% | 117,000 |
| Coca-Cola | Beverage | 47,061 | 2.90% | 69,700 |
| TIAA | Financials | 46,946 | 2.60% | 15,623 |
| Travelers | Insurance | 46,423 | 12.20% | 34,000 |
| Eli Lilly | Pharmaceutical | 45,043 | 32.00% | 47,000 |

**Data matches**

<details>
<summary>Checking column Employees:</summary>

| From Wikipedia | From Firecrawl | Difference |
| ---: | ---: | ---: |
| Employees | Employees |  |
| 2,100,000 | 2,100,000 | 0 |
| 1,556,000 | 1,556,000 | 0 |
| 400,000 | 400,000 | 0 |
| 164,000 | 164,000 | 0 |
| 259,500 | 259,500 | 0 |
| 392,400 | 392,400 | 0 |
| 183,323 | 183,323 | 0 |
| 60,900 | 60,900 | 0 |
| 48,000 | 48,000 | 0 |
| 44,000 | 44,000 | 0 |
| 317,233 | 317,233 | 0 |
| 333,000 | 333,000 | 0 |
| 72,398 | 72,398 | 0 |
| 228,000 | 228,000 | 0 |
| 48,411 | 48,411 | 0 |
| 45,298 | 45,298 | 0 |
| 213,193 | 213,193 | 0 |
| 162,000 | 162,000 | 0 |
| 171,000 | 171,000 | 0 |
| 103,679 | 103,679 | 0 |
| 227,855 | 227,855 | 0 |
| 74,067 | 74,067 | 0 |
| 60,500 | 60,500 | 0 |
| 470,100 | 470,100 | 0 |
| 8,200 | 8,200 | 0 |
| 252,500 | 252,500 | 0 |
| 409,000 | 409,000 | 0 |
| 13,200 | 13,200 | 0 |
| 18,300 | 18,300 | 0 |
| 99,600 | 99,600 | 0 |
| 36,000 | 36,000 | 0 |
| 46,500 | 46,500 | 0 |
| 217,502 | 217,502 | 0 |
| 9,910 | 9,910 | 0 |
| 182,000 | 182,000 | 0 |
| 67,381 | 67,381 | 0 |
| 140,990 | 140,990 | 0 |
| 8,090 | 8,090 | 0 |
| 65,680 | 65,680 | 0 |
| 80,478 | 80,478 | 0 |
| 440,000 | 440,000 | 0 |
| 4,500 | 4,500 | 0 |
| 125,665 | 125,665 | 0 |
| 108,000 | 108,000 | 0 |
| 319,000 | 319,000 | 0 |
| 205,040 | 205,040 | 0 |
| 372,180 | 372,180 | 0 |
| 138,100 | 138,100 | 0 |
| 422,100 | 422,100 | 0 |
| 43,213 | 43,213 | 0 |
| 108,000 | 108,000 | 0 |
| 215,500 | 215,500 | 0 |
| 16,248 | 16,248 | 0 |
| 186,000 | 186,000 | 0 |
| 196,650 | 196,650 | 0 |
| 76,000 | 76,000 | 0 |
| 66,308 | 66,308 | 0 |
| 75,100 | 75,100 | 0 |
| 121,000 | 121,000 | 0 |
| 45,000 | 45,000 | 0 |
| 271,000 | 271,000 | 0 |
| 37,936 | 37,936 | 0 |
| 172,000 | 172,000 | 0 |
| 112,900 | 112,900 | 0 |
| 74,000 | 74,000 | 0 |
| 55,200 | 55,200 | 0 |
| 81,000 | 81,000 | 0 |
| 284,500 | 284,500 | 0 |
| 15,131 | 15,131 | 0 |
| 103,000 | 103,000 | 0 |
| 255,000 | 255,000 | 0 |
| 22,453 | 22,453 | 0 |
| 25,750 | 25,750 | 0 |
| 107,300 | 107,300 | 0 |
| 11,800 | 11,800 | 0 |
| 364,000 | 364,000 | 0 |
| 55,000 | 55,000 | 0 |
| 7,800 | 7,800 | 0 |
| 94,500 | 94,500 | 0 |
| 36,815 | 36,815 | 0 |
| 133,300 | 133,300 | 0 |
| 52,600 | 52,600 | 0 |
| 90,400 | 90,400 | 0 |
| 58,000 | 58,000 | 0 |
| 138,000 | 138,000 | 0 |
| 108,900 | 108,900 | 0 |
| 159,000 | 159,000 | 0 |
| 37,000 | 37,000 | 0 |
| 55,524 | 55,524 | 0 |
| 78,400 | 78,400 | 0 |
| 40,000 | 40,000 | 0 |
| 4,200 | 4,200 | 0 |
| 38,018 | 38,018 | 0 |
| 34,100 | 34,100 | 0 |
| 26,125 | 26,125 | 0 |
| 117,000 | 117,000 | 0 |
| 69,700 | 69,700 | 0 |
| 15,623 | 15,623 | 0 |
| 34,000 | 34,000 | 0 |
| 47,000 | 47,000 | 0 |

</details>

#### Check Against 10-K

Checking Centene's 2024 Total revenue:

- 10-K: Consolidated Total $ 163,071
- Firecrawl: $ 163,071

**Matches**

---

> **Note:** The Markdown formatting in the "Source notes" section and the
> sections below it was done by Claude. Only the formatting changed;
> Rolland's wording was kept as written.

## A Source I checked

- **Company:** CAVA Group, Inc.
- **Type of business:** publicly-traded Mediterranean fast-casual restaurant
- **Question:** What areas in Los Angeles county don't have many fast-casual restaurants and don't have many Mediterranean restaurants?
- **Data Needed:** restaurants in Los Angeles county with a) their cuisine b) their price level (\$\$ per Yelp) and c) location. For this part, let's go with c) locations of restaurants in LA County
- **Where would I look for it:** I'd start with Yelp - it has an API and additional developers' resources

**From Claude's search:**

1. **Listing of Active Businesses (City of Los Angeles)**

   - **URL:** https://data.lacity.org/A-Prosperous-City/Listing-of-Active-Businesses/6rrh-rzua
   - **How to get it:** export it from that page, or use the API at https://data.lacity.org/resource/6rrh-rzua.json. The full file has 647,214 businesses, so filter it:
     - **Restaurants:** naics codes 722511, 722513 and 722514, plus the older 722110 and 722211
     - **Inside the city:** `council_district` is not 0
   - **Expected size:** about 9,960 restaurants, nearly all with a location filled in. I didn't check the coordinates' accuracy.
   - **Original source:** business registrations held by the LA Office of Finance. Industry codes are self-reported.
   - **License:** public domain (CC0)
   - **Watch for:** a business stays "active" until its owner reports closing, so some closed restaurants may remain. The legal name can also differ from the name on the sign (`dba_name`).

2. **Overture Maps Places**

   - **URL:** https://docs.overturemaps.org/guides/places/
   - **How to get it:**
     - **Small areas:** use "Download Visible" at https://explore.overturemaps.org
     - **Whole city:** use the free overturemaps Python tool or DuckDB with a box around LA. Then trim to the city boundary, because the box will include places like Santa Monica and Beverly Hills.
     - **Restaurants:** keep rows with restaurant in `taxonomy.hierarchy`. This can include cafes, so you may need to exclude those.
   - **Original source:** combined from several providers, mainly Meta, plus BrightQuery, Foursquare, Microsoft and others. Each record has a sources field.
   - **License:** CDLA Permissive 2.0, Apache 2.0 and CC0, depending on the provider
   - **Watch for:** Overture itself warns of duplicates, a "high junk rate" and missing details. Filter on its confidence score and remove duplicates.

I would use Overture Maps Places as, according to Claude, the dataset contains cuisine as well as open/closed status. I could download it directly but to make it programmatic and repeatable (with or without an agent), I'd install Overture's Python client and download that way. It's listed as an easy way in Overture Map's site. The data is in GeoParquet or GeoJSON.

## Which Method First

I decided to look at CAVA Group, Inc, which is a chain of Mediterranean-style fast-casual restaurants (like Chipotle) and asked the question "Where in Los Angeles city is there a small number of fast-casual and a small number of Mediterranean restaurants?" to try and find a potential new location for expansion. Although I would personally probably start with Yelp and their developer API, to see what type of results I'd find, I wrote a Claude prompt that asked Claude to look for a couple of datasets that contain longitude and latitude of restaurants as a starting point. I then asked Claude to question me to clarify before doing anything. We settled on LA City, and that my requirement was longitude / latitude of restaurants although desired fields would be cuisine, price level, and whether the restaurant was open or closed. Claude returned 2 dataset locations: a) Listing of Active Businesses and b) Overture Maps Places. Because Overture Maps Places also contains open/closed and cuisine, I would start with that dataset, pull using python (no API needed), and the data comes in GeoParquet or GeoJSON. We wouldn't use any data that CAVA didn't allow through our agent (i.e., we'd make sure that any private CAVA data gets sign-off before putting it through AI). Checking data would include dataset counts, CAVA locations are all found in the dataset, and checking data for duplicates, missing values. May need to trim data to LA.

---

**Key check (run by Claude, 2026-12-19):** `workshop-03/pulls/check_key.py` searched every file Git would commit, tracked or untracked, and the full Git history for the exact value of my Census API key, and did not find it.
