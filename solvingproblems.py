# -*- coding: utf-8 -*-
"""
Created on Thu Aug  7 14:21:28 2025

@author: Asus
"""
merge = []
def merge_strings(word1 , word2):
    merged=[]
    min_len = min(len(word1), len(word2))

    for i in range(min_len):
        merged.append(word1[i])  # word1'den karakter ekle
        merged.append(word2[i])  # word2'den karakter ekle
    
    # 2. Kalan karakterleri kontrol et ve ekle
    if len(word1) > min_len:
        merged.append(word1[min_len:])  # word1'in kalanını ekle
    elif len(word2) > min_len:
        merged.append(word2[min_len:])
                            
    return ''.join(merged)  # Listeyi stringe çevir  
                                                
print(merge_strings("abc", "pqr"))    # Çıktı: "apbqcr" (Adım 1 tamamlandı, Adım 2'ye gerek yok)
print(merge_strings("ab", "pqrs"))    # Çıktı: "apbqrs" (Adım 1: "apbq", Adım 2: "rs" eklendi)
print(merge_strings("abcd", "pq"))    # Çıktı: "apbqcd" (Adım 1: "apbq", Adım 2: "cd" eklendi)


#####
class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str: 
        #string e çevirdi
        merged = []  # Sonuçları tutacak listeyi başlatıyoruz
        min_len = min(len(word1), len(word2))  # En kısa kelimenin uzunluğunu buluyoruz
        
        # Her iki kelimeden sırayla karakterler ekle
        for i in range(min_len):
            merged.append(word1[i])  # word1'den bir karakter ekle
            merged.append(word2[i])  # word2'den bir karakter ekle
        
        # Kalan karakterleri ekle
        merged.append(word1[min_len:])  # Eğer word1 uzun ise kalan kısmı ekle
        merged.append(word2[min_len:])  # Eğer word2 uzun ise kalan kısmı ekle
        
        # Listeyi birleştirip geri döndürüyoruz
        return ''.join(merged)

# Test
sol = Solution()

# Test case 1
print(sol.mergeAlternately("abc", "pqr"))  # Çıktı: "apbqcr"

# Test case 2
print(sol.mergeAlternately("ab", "pqrs"))  # Çıktı: "apbqrs"

# Test case 3
print(sol.mergeAlternately("abcd", "pq"))  # Çıktı: "apbqcd"

                            