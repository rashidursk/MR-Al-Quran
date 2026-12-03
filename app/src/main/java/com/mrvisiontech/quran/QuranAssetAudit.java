package com.mrvisiontech.quran;

import java.io.*;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.*;

/** Read-only verification of the packaged Indo-Pak files, not scholarly certification. */
final class QuranAssetAudit {
    static final String PIN = "8fe50e61ed0bca529e036c781e72d604ea0c07ddff987b2960f29dde39138c58";
    static final int COUNT = 614;
    interface Open { InputStream open(String path) throws IOException; }
    interface Progress { boolean update(int completed); }
    static final class Result {
        int passed, failed;
        final List<String> failures = new ArrayList<>();
    }
    private static String sha(InputStream in) throws Exception {
        MessageDigest digest = MessageDigest.getInstance("SHA-256");
        byte[] buffer = new byte[8192];
        int n;
        while ((n = in.read(buffer)) != -1) {
            if (Thread.currentThread().isInterrupted()) throw new InterruptedIOException();
            digest.update(buffer, 0, n);
        }
        StringBuilder hex = new StringBuilder(64);
        for (byte b : digest.digest()) { int v = b & 255; hex.append(Character.forDigit(v >>> 4, 16)).append(Character.forDigit(v & 15, 16)); }
        return hex.toString();
    }
    static Result verify(InputStream manifest, Open open, Progress progress) throws Exception {
        ByteArrayOutputStream out = new ByteArrayOutputStream();
        byte[] buffer = new byte[4096];
        int n;
        while ((n = manifest.read(buffer)) != -1) {
            if (out.size() + n > 100000) throw new IOException("Invalid manifest size");
            out.write(buffer, 0, n);
        }
        byte[] bytes = out.toByteArray();
        if (!PIN.equals(sha(new ByteArrayInputStream(bytes)))) throw new IOException("Manifest hash mismatch");
        Map<String,String> entries = new LinkedHashMap<>();
        for (String line : new String(bytes, StandardCharsets.US_ASCII).split("\n")) {
            String[] fields = line.split("\t", -1);
            if (fields.length != 2 || !fields[1].matches("[0-9a-f]{64}") || entries.put(fields[0], fields[1]) != null) throw new IOException("Invalid manifest entry");
        }
        Set<String> expected = new HashSet<>(Arrays.asList("ayahs.json", "font.ttf", "info.json", "index.json"));
        for (int i = 1; i <= 610; i++) expected.add("pages/" + i + ".json");
        if (!entries.keySet().equals(expected)) throw new IOException("Invalid manifest coverage");
        Result result = new Result();
        for (Map.Entry<String,String> entry : entries.entrySet()) {
            if (Thread.currentThread().isInterrupted() || !progress.update(result.passed + result.failed)) throw new InterruptedIOException();
            boolean ok;
            try (InputStream input = open.open(entry.getKey())) { ok = entry.getValue().equals(sha(input)); }
            catch (InterruptedIOException e) { throw e; }
            catch (IOException e) { ok = false; }
            if (ok) result.passed++;
            else { result.failed++; if (result.failures.size() < 8) result.failures.add(entry.getKey()); }
        }
        if (!progress.update(COUNT)) throw new InterruptedIOException();
        return result;
    }
}
