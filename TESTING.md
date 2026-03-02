# Testing Strategy

## What Was Tested

- All core calculation functions (add, subtract, multiply, divide)
- Division by zero handling
- Negative numbers
- Decimal numbers
- Clear/reset behavior
- Interaction between input layer and calculation logic (integration tests)

## What Was Not Tested

- Graphical user interface (no GUI implemented)
- Performance testing
- Security testing
- Stress testing

This project focuses on functional correctness rather than non-functional qualities.

---

# Relation to Lecture Concepts

## Testing Pyramid

This project follows the Testing Pyramid principle:
- Majority of tests are **Unit Tests** (8 tests)
- Smaller number of **Integration Tests** (2 tests)
- No UI/E2E tests (not required for this assignment)

This reflects proper proportion: many small unit tests, fewer integration tests.

## Black-box vs White-box Testing

- Unit tests use a **white-box approach**, because internal logic is directly tested.
- Integration tests use a **black-box approach**, because we test the system through the input-processing interface without accessing internal methods.

## Functional vs Non-Functional Testing

This project focuses on **functional testing**:
- Verifying correct outputs for given inputs.
- Ensuring errors (division by zero) are handled properly.

Non-functional aspects like performance or usability were intentionally not tested.

## Regression Testing

The test suite can be reused in future updates.  
If new features are added or existing logic is modified, running `python -m pytest` will immediately detect regressions.

---

# Test Results Summary

| Test Name | Type | Status |
|-----------|------|--------|
| test_add | Unit | Passed |
| test_subtract | Unit | Passed |
| test_multiply | Unit | Passed |
| test_divide | Unit | Passed |
| test_divide_by_zero | Unit | Passed |
| test_negative_numbers | Unit | Passed |
| test_decimal_numbers | Unit | Passed |
| test_clear | Unit | Passed |
| test_full_add_flow | Integration | Passed |
| test_clear_like_reset_flow | Integration | Passed |