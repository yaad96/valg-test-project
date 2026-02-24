package com.example;

import org.junit.Test;
import static org.junit.Assert.*;

import java.util.*;

public class CollectionUtilsTest {

    @Test
    public void testFilterOut() {
        List<String> input = Arrays.asList("apple", "banana", "apple", "cherry");
        List<String> result = CollectionUtils.filterOut(new ArrayList<>(input), "apple");
        assertEquals(2, result.size());
        assertFalse(result.contains("apple"));
        assertTrue(result.contains("banana"));
        assertTrue(result.contains("cherry"));
    }

    @Test
    public void testFilterOutNoMatch() {
        List<String> input = Arrays.asList("a", "b", "c");
        List<String> result = CollectionUtils.filterOut(new ArrayList<>(input), "z");
        assertEquals(3, result.size());
    }

    @Test
    public void testCountOccurrences() {
        List<String> items = Arrays.asList("a", "b", "a", "c", "b", "a");
        Map<String, Integer> counts = CollectionUtils.countOccurrences(items);
        assertEquals(Integer.valueOf(3), counts.get("a"));
        assertEquals(Integer.valueOf(2), counts.get("b"));
        assertEquals(Integer.valueOf(1), counts.get("c"));
    }

    @Test
    public void testCountOccurrencesEmpty() {
        Map<String, Integer> counts = CollectionUtils.countOccurrences(new ArrayList<>());
        assertTrue(counts.isEmpty());
    }

    @Test
    public void testMergeMaps() {
        Map<String, Integer> a = new HashMap<>();
        a.put("x", 1);
        a.put("y", 2);

        Map<String, Integer> b = new HashMap<>();
        b.put("y", 3);
        b.put("z", 4);

        Map<String, Integer> result = CollectionUtils.mergeMaps(a, b);
        assertEquals(Integer.valueOf(1), result.get("x"));
        assertEquals(Integer.valueOf(5), result.get("y"));
        assertEquals(Integer.valueOf(4), result.get("z"));
    }

    @Test
    public void testMergeMapsEmpty() {
        Map<String, Integer> result = CollectionUtils.mergeMaps(new HashMap<>(), new HashMap<>());
        assertTrue(result.isEmpty());
    }

    @Test
    public void testToSortedSet() {
        List<Integer> input = Arrays.asList(3, 1, 4, 1, 5, 9, 2, 6);
        Set<Integer> result = CollectionUtils.toSortedSet(input);
        assertEquals(7, result.size()); // duplicates removed
        // Verify sorted order
        Integer prev = null;
        for (Integer val : result) {
            if (prev != null) {
                assertTrue(val > prev);
            }
            prev = val;
        }
    }

    @Test(expected = UnsupportedOperationException.class)
    public void testToSortedSetIsUnmodifiable() {
        List<String> input = Arrays.asList("b", "a");
        Set<String> result = CollectionUtils.toSortedSet(input);
        result.add("c"); // Should throw UnsupportedOperationException
    }

    @Test
    public void testUnsafeRemoveEven() {
        List<Integer> input = Arrays.asList(1, 2, 3, 4, 5, 6);
        // This method catches the ConcurrentModificationException internally
        List<Integer> result = CollectionUtils.unsafeRemoveEven(input);
        assertNotNull(result);
    }

    @Test
    public void testRemoveNullValues() {
        Map<String, String> input = new HashMap<>();
        input.put("a", "hello");
        input.put("b", null);
        input.put("c", "world");
        input.put("d", null);

        Map<String, String> result = CollectionUtils.removeNullValues(input);
        assertEquals(2, result.size());
        assertTrue(result.containsKey("a"));
        assertTrue(result.containsKey("c"));
        assertFalse(result.containsKey("b"));
        assertFalse(result.containsKey("d"));
    }

    @Test
    public void testCreateSyncList() {
        List<String> result = CollectionUtils.createSyncList("x", "y", "z");
        assertEquals(3, result.size());
        assertEquals("x", result.get(0));
    }

    @Test
    public void testSortedCopy() {
        List<Integer> input = Arrays.asList(5, 3, 8, 1, 9);
        List<Integer> result = CollectionUtils.sortedCopy(input);
        assertEquals(Arrays.asList(1, 3, 5, 8, 9), result);
        // Original should be unchanged
        assertEquals(Integer.valueOf(5), input.get(0));
    }

    @Test
    public void testSortedCopyStrings() {
        List<String> input = Arrays.asList("banana", "apple", "cherry");
        List<String> result = CollectionUtils.sortedCopy(input);
        assertEquals(Arrays.asList("apple", "banana", "cherry"), result);
    }

    @Test
    public void testIteratorPattern() {
        // Exercises iterator hasNext/next pattern that Valg monitors
        List<String> items = new ArrayList<>(Arrays.asList("one", "two", "three"));
        Iterator<String> it = items.iterator();
        StringBuilder sb = new StringBuilder();
        while (it.hasNext()) {
            sb.append(it.next()).append(" ");
        }
        assertEquals("one two three ", sb.toString());
    }

    @Test
    public void testMapEntrySetIteration() {
        // Exercises Map entrySet iteration pattern
        Map<String, Integer> map = new HashMap<>();
        map.put("a", 1);
        map.put("b", 2);
        map.put("c", 3);

        int sum = 0;
        for (Map.Entry<String, Integer> entry : map.entrySet()) {
            sum += entry.getValue();
        }
        assertEquals(6, sum);
    }

    @Test
    public void testGetFirst() {
        // VIOLATION: Iterator_HasNext — next() without hasNext()
        List<String> items = Arrays.asList("alpha", "beta");
        String first = CollectionUtils.getFirst(items);
        assertEquals("alpha", first);
    }

    @Test
    public void testJoinSyncList() {
        // VIOLATION: Collections_SynchronizedCollection — iterating without synchronized block
        List<String> syncList = CollectionUtils.createSyncList("a", "b", "c");
        String result = CollectionUtils.joinSyncList(syncList);
        assertTrue(result.contains("a"));
        assertTrue(result.contains("b"));
        assertTrue(result.contains("c"));
    }

    @Test
    public void testBuildCharSequenceMap() {
        // VIOLATION: CharSequence_NotInMap — mutable StringBuilder as HashMap key
        Map<CharSequence, Integer> map = CollectionUtils.buildCharSequenceMap();
        assertEquals(2, map.size());
    }
}
