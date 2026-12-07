package com.yuzhou.service.impl;

import com.baomidou.mybatisplus.core.toolkit.Wrappers;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.yuzhou.common.exception.BizException;
import com.yuzhou.domain.entity.Artisan;
import com.yuzhou.domain.entity.Category;
import com.yuzhou.domain.entity.HerbBatch;
import com.yuzhou.domain.entity.Product;
import com.yuzhou.domain.entity.ProductImage;
import com.yuzhou.domain.entity.ProductSku;
import com.yuzhou.domain.entity.Review;
import com.yuzhou.domain.mapper.ArtisanMapper;
import com.yuzhou.domain.mapper.CategoryMapper;
import com.yuzhou.domain.mapper.HerbBatchMapper;
import com.yuzhou.domain.mapper.ProductImageMapper;
import com.yuzhou.domain.mapper.ProductMapper;
import com.yuzhou.domain.mapper.ProductSkuMapper;
import com.yuzhou.domain.mapper.ReviewMapper;
import com.yuzhou.service.ProductService;
import com.yuzhou.service.dto.ProductQueryDTO;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.util.StringUtils;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@Service
@RequiredArgsConstructor
public class ProductServiceImpl implements ProductService {

    private final ProductMapper productMapper;
    private final ProductImageMapper productImageMapper;
    private final ProductSkuMapper productSkuMapper;
    private final ArtisanMapper artisanMapper;
    private final HerbBatchMapper herbBatchMapper;
    private final ReviewMapper reviewMapper;
    private final CategoryMapper categoryMapper;

    @Override
    public Page<Product> page(ProductQueryDTO query) {
        Page<Product> page = new Page<>(query.getPageNum(), query.getPageSize());
        var wrapper = Wrappers.<Product>lambdaQuery().eq(Product::getStatus, 1);
        if (query.getCategoryId() != null) {
            List<Long> ids = new ArrayList<>();
            ids.add(query.getCategoryId());
            List<Category> children = categoryMapper.selectList(
                    Wrappers.<Category>lambdaQuery().eq(Category::getParentId, query.getCategoryId()));
            for (Category child : children) {
                ids.add(child.getId());
            }
            wrapper.in(Product::getCategoryId, ids);
        }
        if (query.getIsHerb() != null) {
            wrapper.eq(Product::getIsHerb, query.getIsHerb());
        }
        if (StringUtils.hasText(query.getKeyword())) {
            wrapper.and(w -> w.like(Product::getName, query.getKeyword())
                    .or().like(Product::getSubtitle, query.getKeyword()));
        }
        if ("priceAsc".equals(query.getSortBy())) {
            wrapper.orderByAsc(Product::getPrice);
        } else if ("priceDesc".equals(query.getSortBy())) {
            wrapper.orderByDesc(Product::getPrice);
        } else if ("new".equals(query.getSortBy())) {
            wrapper.orderByDesc(Product::getCreateTime);
        } else {
            wrapper.orderByDesc(Product::getSales);
        }
        return productMapper.selectPage(page, wrapper);
    }

    @Override
    public Map<String, Object> detail(Long id) {
        Product product = productMapper.selectById(id);
        if (product == null || product.getStatus() == null || product.getStatus() == 0) {
            throw new BizException("商品不存在或已下架");
        }
        List<ProductImage> images = productImageMapper.selectList(
                Wrappers.<ProductImage>lambdaQuery().eq(ProductImage::getProductId, id).orderByAsc(ProductImage::getSort));
        List<ProductSku> skus = productSkuMapper.selectList(
                Wrappers.<ProductSku>lambdaQuery().eq(ProductSku::getProductId, id));
        Artisan artisan = product.getArtisanId() == null ? null : artisanMapper.selectById(product.getArtisanId());
        List<HerbBatch> batches = herbBatchMapper.selectList(
                Wrappers.<HerbBatch>lambdaQuery().eq(HerbBatch::getProductId, id));
        List<Review> reviews = reviewMapper.selectList(
                Wrappers.<Review>lambdaQuery().eq(Review::getProductId, id).orderByDesc(Review::getCreateTime).last("limit 20"));

        Map<String, Object> map = new HashMap<>();
        map.put("product", product);
        map.put("images", images);
        map.put("skus", skus);
        map.put("artisan", artisan);
        map.put("herbBatches", batches);
        map.put("reviews", reviews);
        return map;
    }

    @Override
    public List<Category> categoryTree() {
        List<Category> all = categoryMapper.selectList(
                Wrappers.<Category>lambdaQuery().eq(Category::getStatus, 1).orderByAsc(Category::getSort));
        List<Category> roots = new ArrayList<>();
        for (Category c : all) {
            if (c.getParentId() == null || c.getParentId() == 0) {
                roots.add(c);
            }
        }
        return roots;
    }

    @Override
    public List<Product> recommend(int limit) {
        return productMapper.selectList(Wrappers.<Product>lambdaQuery()
                .eq(Product::getStatus, 1)
                .orderByDesc(Product::getSales)
                .last("limit " + limit));
    }
}
