# Douglas Wiebe

**Technical support · Business software · Automotive diagnostics**  
Eleuthera, The Bahamas · [LinkedIn](https://www.linkedin.com/in/dougster1)

I started out diagnosing vehicles in Alberta and went on to manage a service department. Today I build software for the people on both sides of the service counter.

One question I bring from the shop to software support is **what changed between the last successful run and the first failure?** A missing report might mean the file never arrived, processing stopped, or the user can't see a record that exists. Each possibility calls for a different check.

## Three problems I've worked on

| Problem | How I approached it |
| --- | --- |
| A parts counter needs current inventory from a Windows application. | Built a Python inventory bridge and used a simulated customer application to test how updates move from the desktop agent through an API. |
| A technician needs to know where a diagnostic report went. | Preserved the original PDF and tracked intake status so staff could follow the report through processing. |
| A towing invoice needs to show why the billed distance differs from the odometer. | Separated the loading charge from mileage and applied the one-way billing rule to round-trip distance. |

## Try a support case

[Three runnable examples](https://github.com/dougster1/dougster1/tree/main/support-cases) use fictional data. They cover a missing inventory update, a disputed invoice and a report that appears to be missing. Each includes a test and a customer-facing explanation.

## Tools I use

- **Applications** — React, TypeScript, Supabase and Stripe
- **Integration and testing** — Python, REST APIs, GitHub and automated tests
- **Operations** — work orders, estimates, service documentation and customer follow-up

I use AI-assisted development tools and check results against the business rules behind each workflow. The examples here are written separately from client systems.

