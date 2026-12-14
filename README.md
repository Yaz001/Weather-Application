# Weather Application

A responsive weather dashboard with city search, opt-in device location, daily outlooks and hourly temperature trends.

![Weather dashboard — illustrative sample mode](docs/screenshots/dashboard-cover.png)

[Mobile preview](docs/screenshots/dashboard-mobile.png)

## Experience

- City lookup and weather forecasts from Open-Meteo, without an embedded API key.
- Current conditions, humidity, apparent temperature, wind and a seven-day outlook.
- Hourly graph built from forecast values, with Celsius/Fahrenheit controls.
- Location permission requested only after the user chooses it.
- Loading/error feedback and stale-request protection for city searches.
- Explicit illustrative sample mode for previewing the design without provider requests.

## Stack and source

ASP.NET Core MVC 8 · JavaScript · CSS · Open-Meteo

`src/app/Views/Home/Index.cshtml` is the page; `wwwroot/css/site.css` and `wwwroot/js/site.js` contain the interface. Existing server coordinate endpoints remain in `Controllers/HomeController.cs`.

## Run

```sh
dotnet restore src/app/WeatherApplication.csproj
dotnet run --project src/app/WeatherApplication.csproj
```

Open the local address printed by the application. Search for a city for a provider request, or append `?demo=1` for labelled illustrative values. No geocoding credential is required by the new frontend.

## Verification

The MVC application builds and serves its page locally. Browser checks cover unit conversion, daily/hourly rendering, missing-city feedback, sample reset and responsive layouts. Positive and missing-city HTTP behavior are exercised with controlled browser fixtures. A separate live provider smoke check returned HTTP 200 for geocoding/forecast, with seven daily and 168 hourly entries.

[Browser tests](tests/README.md)
