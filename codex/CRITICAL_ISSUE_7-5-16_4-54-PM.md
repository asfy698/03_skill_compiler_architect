# CRITICAL ISSUE LOG

## Issue: Quota Exhausted Immediately After Reset

**Date:** 2026-07-05  
**Time:** ~16:30 IST (quota reset) → exhausted within minutes  
**Severity:** CRITICAL  

## Root Cause

A **hourly cron job (task-108)** was set up by Antigravity to monitor and auto-restart dead teamwork orchestrators.

When the quota reset at 4:30 PM IST:
1. Cron fired immediately → tried to restart 2 teamwork_preview orchestrators
2. Each spawn attempt consumed quota tokens even when they instantly failed (429)
3. Retry loops fired every ~8 minutes (cron + backoff spam)
4. Fresh quota exhausted in minutes

## Impact

- ~3 hours of waiting for quota reset wasted for worker_2
- ~6 hours of waiting for quota reset wasted after codex continued worker_3's task
- No actual code work was completed during this window
- GPT Codex had to take over to finish the project
- After that when limit refreshed after codex finished the next antigravity prompt exhaused all tokens in a single request at 4 30 pm

## Resolution

- Cron task-108: stopped (was in DONE state)
- Legacy Teamwork Orchestrator: killed
- Redo Teamwork Orchestrator: killed
- All background processes cleared

## Prevention

- **Do NOT** set up cron jobs that auto-restart agents on quota-exhausted errors
- Wait for quota reset THEN manually trigger agents
- Use `/schedule` only for one-shot timers, not polling loops that spawn agents
