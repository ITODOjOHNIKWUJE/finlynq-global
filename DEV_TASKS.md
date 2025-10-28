
# FinLynq Development Tasks (initial backlog)

## Priority: High
- [ ] Implement user registration + login with hashed passwords (Argon2/bcrypt)
- [ ] Implement Postgres DB integration + SQLAlchemy models (users, accounts, ledger)
- [ ] Implement secure webhook handlers for Paystack/Monnify with signature verification
- [ ] Implement virtual account creation and mapping to users
- [ ] Implement ledger double-entry accounting and reconciliation job

## Priority: Medium
- [ ] Implement KYC flow integration (BVN, ID upload, liveness)
- [ ] Implement crypto buy/sell via exchange partner API (Coinbase/Binance)
- [ ] Build React Native app screens and API integration
- [ ] Add automated tests and CI (pytest, GitHub Actions)

## Priority: Low
- [ ] Agent onboarding UI + dashboard
- [ ] Merchant POS integration and settlement reports
- [ ] Lending module and credit scoring based on transactions
