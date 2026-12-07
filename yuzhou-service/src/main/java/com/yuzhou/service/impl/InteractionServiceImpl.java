package com.yuzhou.service.impl;

import com.baomidou.mybatisplus.core.toolkit.Wrappers;
import com.yuzhou.common.exception.BizException;
import com.yuzhou.domain.entity.Favorite;
import com.yuzhou.domain.entity.Product;
import com.yuzhou.domain.entity.Review;
import com.yuzhou.domain.mapper.FavoriteMapper;
import com.yuzhou.domain.mapper.ProductMapper;
import com.yuzhou.domain.mapper.ReviewMapper;
import com.yuzhou.service.InteractionService;
import com.yuzhou.service.dto.ReviewDTO;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@Service
@RequiredArgsConstructor
public class InteractionServiceImpl implements InteractionService {

    private final ReviewMapper reviewMapper;
    private final FavoriteMapper favoriteMapper;
    private final ProductMapper productMapper;

    @Override
    public void addReview(Long userId, ReviewDTO dto) {
        Product product = productMapper.selectById(dto.getProductId());
        if (product == null) {
            throw new BizException("商品不存在");
        }
        Review review = new Review();
        review.setProductId(dto.getProductId());
        review.setOrderId(dto.getOrderId());
        review.setUserId(userId);
        review.setRating(dto.getRating());
        review.setContent(dto.getContent());
        review.setImages(dto.getImages());
        reviewMapper.insert(review);
    }

    @Override
    public List<Review> listReview(Long productId) {
        return reviewMapper.selectList(Wrappers.<Review>lambdaQuery()
                .eq(Review::getProductId, productId)
                .orderByDesc(Review::getCreateTime));
    }

    @Override
    public void addFavorite(Long userId, Long productId) {
        Long count = favoriteMapper.selectCount(Wrappers.<Favorite>lambdaQuery()
                .eq(Favorite::getUserId, userId).eq(Favorite::getProductId, productId));
        if (count != null && count > 0) {
            return;
        }
        Favorite favorite = new Favorite();
        favorite.setUserId(userId);
        favorite.setProductId(productId);
        favoriteMapper.insert(favorite);
    }

    @Override
    public void removeFavorite(Long userId, Long productId) {
        favoriteMapper.delete(Wrappers.<Favorite>lambdaQuery()
                .eq(Favorite::getUserId, userId).eq(Favorite::getProductId, productId));
    }

    @Override
    public List<Map<String, Object>> listFavorite(Long userId) {
        List<Favorite> favorites = favoriteMapper.selectList(Wrappers.<Favorite>lambdaQuery()
                .eq(Favorite::getUserId, userId).orderByDesc(Favorite::getCreateTime));
        List<Map<String, Object>> result = new ArrayList<>();
        for (Favorite favorite : favorites) {
            Product product = productMapper.selectById(favorite.getProductId());
            if (product == null) {
                continue;
            }
            Map<String, Object> map = new HashMap<>();
            map.put("productId", product.getId());
            map.put("name", product.getName());
            map.put("mainImage", product.getMainImage());
            map.put("price", product.getPrice());
            map.put("createTime", favorite.getCreateTime());
            result.add(map);
        }
        return result;
    }
}
