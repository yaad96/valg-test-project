package com.example;

import java.util.*;

/**
 * Utility class with common collection operations.
 * Designed to exercise patterns monitored by Valg's MOP properties.
 */
public class CollectionUtils {

    /**
     * Filters a list, removing elements that match the predicate.
     * Uses an iterator for safe removal.
     */
    public static <T> List<T> filterOut(List<T> list, T valueToRemove) {
        List<T> result = new ArrayList<>(list);
        Iterator<T> it = result.iterator();
        while (it.hasNext()) {
            T item = it.next();
            if (item.equals(valueToRemove)) {
                it.remove();
            }
        }
        return result;
    }

    /**
     * Counts occurrences of each element in a collection.
     */
    public static <T> Map<T, Integer> countOccurrences(Collection<T> items) {
        Map<T, Integer> counts = new HashMap<>();
        for (T item : items) {
            counts.put(item, counts.getOrDefault(item, 0) + 1);
        }
        return counts;
    }

    /**
     * Merges two maps. If a key exists in both, values are summed.
     */
    public static Map<String, Integer> mergeMaps(Map<String, Integer> a, Map<String, Integer> b) {
        Map<String, Integer> result = new HashMap<>(a);
        for (Map.Entry<String, Integer> entry : b.entrySet()) {
            result.merge(entry.getKey(), entry.getValue(), Integer::sum);
        }
        return result;
    }

    /**
     * Converts a list to an unmodifiable sorted set.
     */
    public static <T extends Comparable<T>> Set<T> toSortedSet(List<T> list) {
        Set<T> sorted = new TreeSet<>(list);
        return Collections.unmodifiableSet(sorted);
    }

    /**
     * Demonstrates unsafe iteration — modifying a list while iterating with a for-each loop.
     * This will trigger a ConcurrentModificationException.
     */
    public static List<Integer> unsafeRemoveEven(List<Integer> numbers) {
        List<Integer> list = new ArrayList<>(numbers);
        Iterator<Integer> it = list.iterator();
        while(it.hasNext()){
            if(it.next()%2 == 0){
                it.remove();
            }
        }
        /*try {
            for (Integer n : list) {
                if (n % 2 == 0) {
                    list.remove(n);  // Unsafe: modifying during for-each iteration
                }
            }
        } catch (ConcurrentModificationException e) {
            // Expected — caught for demonstration
        }*/
        return list;
    }

    /**
     * Uses a map's keySet iterator and modifies the map.
     */
    public static Map<String, String> removeNullValues(Map<String, String> input) {
        Map<String, String> map = new HashMap<>(input);
        Iterator<String> keyIter = map.keySet().iterator();
        while (keyIter.hasNext()) {
            String key = keyIter.next();
            if (map.get(key) == null) {
                keyIter.remove();
            }
        }
        return map;
    }

    /**
     * Creates a synchronized list and performs operations on it.
     */
    public static List<String> createSyncList(String... items) {
        List<String> syncList = Collections.synchronizedList(new ArrayList<>());
        for (String item : items) {
            syncList.add(item);
        }
        return syncList;
    }

    /**
     * Demonstrates using Collections.sort on a list.
     */
    public static <T extends Comparable<T>> List<T> sortedCopy(List<T> input) {
        List<T> copy = new ArrayList<>(input);
        Collections.sort(copy);
        return copy;
    }

    /**
     * VIOLATION: Iterator_HasNext — calls next() without checking hasNext() first.
     */
    public static <T> T getFirst(List<T> list) {
        Iterator<T> it = list.iterator();
        return it.next(); // No hasNext() check — violates Iterator_HasNext
    }

    /**
     * VIOLATION: Collections_SynchronizedCollection — iterates a synchronized
     * collection without wrapping in a synchronized block.
     */
    public static String joinSyncList(List<String> syncList) {
        StringBuilder sb = new StringBuilder();
        for (String s : syncList) { // Unsafe: no synchronized(syncList) block
            sb.append(s).append(",");
        }
        return sb.toString();
    }

    /**
     * VIOLATION: CharSequence_NotInMap — uses a mutable CharSequence (StringBuilder)
     * as a key in a HashMap, which has undefined hashCode behavior.
     */
    public static Map<CharSequence, Integer> buildCharSequenceMap() {
        Map<CharSequence, Integer> map = new HashMap<>();
        StringBuilder key1 = new StringBuilder("hello");
        StringBuilder key2 = new StringBuilder("world");
        map.put(key1, 1);
        map.put(key2, 2);
        return map;
    }
}
