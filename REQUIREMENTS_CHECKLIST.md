# Requirements checklist (MAD-II TMA V2)

Status key: **Code** = implemented in the codebase. **Run** = verified by running it on a local machine (fill in after testing).

## Milestone 0: GitHub setup
| Requirement | Where | Status |
|---|---|---|
| README with project description | `README.md` | Code |
| .gitignore (Python, Flask, Vue, SQLite, Redis) | `.gitignore` | Code |
| Private repo, collaborator MADII-cs2006, commit `Milestone-0 TMA-V2 Setup` | GitHub | Student action |

## Core 1: Database models and schema
| Requirement | Where | Status |
|---|---|---|
| User with roles Admin / Trek Staff / Trekker | `models.py` `User.role` (admin, staff, user) | Code |
| Trek (name, difficulty, duration, slots, assigned staff, status, dates) | `models.py` `Trek` | Code |
| Booking (user, trek, status, booking date, payment status) | `models.py` `Booking` | Code |
| Staff Profile | `models.py` `StaffProfile` (created with each staff) | Code |
| Relationships Trek Staff–Trek, Trek–Booking, User–Booking | `Trek.staff_id`, `Trek.bookings`, `Booking.user` | Code |
| Admin pre-created by a script | `app.py` `seed_admin()` | Code |

## Core 2: Authentication and RBAC
| Requirement | Where | Status |
|---|---|---|
| JWT authentication | `auth_routes.py`, Flask-JWT-Extended | Code |
| Trekker self-register and login | `POST /api/register`, `Register.vue`, `Login.vue` | Code |
| Staff login only, created by admin | `POST /api/admin/staff` (no staff registration route) | Code |
| Admin predefined, no registration | `seed_admin()`; register always sets role `user` | Code |
| Role-based access | `utils.role_required`, `staff_routes.get_my_trek` | Code |
| Redirect to role dashboard after login | `router/index.js` guard, `/` redirect | Code |

## Core 3: Admin dashboard and management
| Requirement | Where | Status |
|---|---|---|
| Dashboard: total treks, users, staff, bookings | `GET /api/admin/dashboard`, `AdminDashboard.vue` | Code |
| Create, update, remove treks | `admin_routes.py` treks routes, `AdminTreks.vue` | Code |
| Add and manage trek staff | `GET/POST /api/admin/staff`, `AdminStaff.vue` | Code |
| Assign trek staff to treks | `PUT /api/admin/treks/<id>/assign` | Code |
| View and manage all treks, users, staff | Admin pages | Code |
| Search by name or ID | `search_filter()` in `admin_routes.py` | Code |
| Blacklist or deactivate users and staff | `PUT /api/admin/people/<id>/status` | Code |
| View all bookings and history | `GET /api/admin/bookings`, `AdminBookings.vue` | Code |
| Statistics and reports | `GET /api/admin/reports`, `AdminReports.vue` | Code |

## Core 4: Trek staff dashboard and operations
| Requirement | Where | Status |
|---|---|---|
| Access only assigned treks | `staff_routes.get_my_trek` | Code |
| Dashboard with assigned treks and registered count | `GET /api/staff/treks`, `StaffDashboard.vue` | Code |
| Update available slots | `PUT /api/staff/treks/<id>` | Code |
| Update status Open / Closed | same route | Code |
| Manage participant list | `GET .../participants`, `PUT /api/staff/bookings/<id>/remove` | Code |
| Mark started / ongoing / completed | `PUT .../start`, `PUT .../complete` (Started = ongoing) | Code |
| View registered users per trek | `StaffTrek.vue` | Code |

## Core 5: User dashboard and booking
| Requirement | Where | Status |
|---|---|---|
| Register, login, update profile | `auth_routes.py` profile GET/PUT, `Profile.vue` | Code |
| View available / open treks | `GET /api/user/treks`, `UserDashboard.vue`, `BrowseTreks.vue` | Code |
| Search and filter by difficulty, location, duration | `user_routes.browse_treks` (query params) | Code |
| Book treks, track booking status | `POST /api/user/bookings`, `MyBookings.vue` | Code |
| View trekking history | `History.vue` | Code |
| View booked treks and trek status | `UserDashboard.vue` | Code |
| Prevent duplicate bookings | `book_trek()` check | Code |
| Prevent booking when full or closed | `book_trek()` status and slot checks | Code |

## Core 6: Booking history and trek status tracking
| Requirement | Where | Status |
|---|---|---|
| Complete trek history per user | `Booking` rows kept; trek with bookings cannot be deleted | Code |
| Booking only when trek is Open | `book_trek()` | Code |
| No overbooking | conditional `UPDATE ... WHERE slots > 0` | Code |
| Booking statuses Booked / Cancelled / Completed | `Booking.status`, complete on trek completion | Code |
| Trek statuses Pending / Approved / Open / Closed / Completed | `Trek.status` (plus Started for ongoing) | Code |
| Only assigned staff manage trek records | `get_my_trek` | Code |
| Admin sees all history; staff sees participants; users see own only | admin, staff and user routes | Code |

## Core 7: Backend jobs (Celery + Redis)
| Requirement | Where | Status |
|---|---|---|
| Celery worker, Celery Beat, Redis | `celery_app.py`, `config.py` | Code |
| Daily reminder for upcoming treks | `tasks.send_daily_reminders`, 08:00 | Code (email) |
| Monthly report for admin (HTML) | `tasks.send_monthly_report`, 1st day 09:00 | Code (email, HTML) |
| Report includes treks conducted, participants, popular treks | `send_monthly_report` | Code |
| User-triggered async CSV export | `POST /api/user/export`, `tasks.export_bookings` | Code |
| Notify user when export is done | `History.vue` / dashboard alert after polling | Code |

## Core 8: Caching with Redis
| Requirement | Where | Status |
|---|---|---|
| Cache frequently accessed endpoint (trek listings) | `browse_treks()` with `redis_client` | Code |
| Cache expiry | `CACHE_TTL = 60` | Code |
| Refresh policy | `clear_trek_cache()` on trek and booking changes | Code |
| Works if Redis is down | exception handling in `browse_treks()` | Code |

## Recommended and optional (not required for core)
| Item | Status |
|---|---|
| Booking confirmation and cancellation notifications | Not implemented |
| Charts (Chart.js) and trends | Not implemented |
| Public landing statistics page | Not implemented |
| Payment simulation | Not implemented (payment_status field exists) |
| PWA "Add to Home Screen" | Not implemented |

## Course stack (from refer image)
| Item | Used |
|---|---|
| Vue 3 CLI | Yes (`vue.config.js`, `vue-cli-service`) |
| Vue Router, Axios, Bootstrap, CSS, localStorage | Yes |
| Flask, Flask routes, Redis, Celery, SQLite, Flask-SQLAlchemy, JWT | Yes |
| Flask-CORS, Flask-Caching, Vite | Removed |

## Manual test script (run after all services are up)
1. Admin login (`admin@tma.com` / `admin123`). Dashboard counts load.
2. Admin: add a trek staff. Create a trek. Assign the staff. Trek shows `Approved`.
3. Staff login. Open the trek, set slots, set status `Open`.
4. Trekker register and login. Trek appears under Available treks. Book it.
5. Book the same trek again: rejected (duplicate). Book a full trek: rejected.
6. Trekker cancels the booking. Slot count goes back up.
7. Trekker exports history as CSV. Worker log shows the task. Alert and download work.
8. Admin: Reports page shows numbers. Admin search by ID finds the trek.
9. Stop Redis, reload trek listing: still loads (from database).
10. Run `python3 -c "from tasks import send_daily_reminders as t; print(t())"` in backend. Email appears in MailHog.
