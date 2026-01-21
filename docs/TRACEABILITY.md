# Traceability Matrix

## Sprint 1 – Book Registration

| User Story | Code | Test Case | Release |
|-----------|------|-----------|---------|
| Add book | add_book() | test_add_book_success | v0.1 |
| Prevent duplicate book | add_book() | test_duplicate_book_error | v0.1 |
## Sprint 2 – Borrow and Return Book

| User Story | Code | Test Case | Release |
|-----------|------|-----------|---------|
| Borrow book | borrow_book() | test_borrow_available_book | v0.2 |
| Prevent double borrow | borrow_book() | test_borrow_unavailable_book_raises_error | v0.2 |
| Return book | return_book() | test_return_book_updates_status | v0.2 |
## Sprint 3 – Library Report

| User Story | Code | Test Case | Release |
|-----------|------|-----------|---------|
| Generate report | generate_report() | test_report_contains_header | v0.3 |
| Report has book entry | generate_report() | test_report_contains_book_entry | v0.3 |
