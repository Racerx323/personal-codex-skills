# Harness Engineering refresh

Update the personal adaptation from 1.8.3 to the MIT-licensed 1.12.5
release on the user's December 14 instruction. Keep repository CLI and
action pins, gates, permissions and publishing policy unchanged.

- AC-001. Verify immutable upstream inputs and align audit and onboarding guidance.
- AC-002. Exercise scope isolation, reference states, incomplete scans and
  threshold handling on disposable inputs. Check comparison guidance by review.
- AC-003. Verify the old manifest, back up outside discovery, deploy only the
  reviewed skill and verify hashes, fresh discovery and repository checks.
  Restore the verified backup if installation fails. No publication.
