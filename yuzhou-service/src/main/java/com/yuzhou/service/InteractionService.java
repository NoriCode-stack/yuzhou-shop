package com.yuzhou.service;

import com.yuzhou.domain.entity.Review;
import com.yuzhou.service.dto.ReviewDTO;

import java.util.List;
import java.util.Map;

public interface InteractionService {

    void addReview(Long userId, ReviewDTO dto);

    List<Review> listReview(Long productId);

    void addFavorite(Long userId, Long productId);

    void removeFavorite(Long userId, Long productId);

    List<Map<String, Object>> listFavorite(Long userId);
}
