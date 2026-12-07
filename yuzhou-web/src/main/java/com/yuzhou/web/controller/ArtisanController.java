package com.yuzhou.web.controller;

import com.baomidou.mybatisplus.core.toolkit.Wrappers;
import com.yuzhou.common.result.R;
import com.yuzhou.domain.entity.Artisan;
import com.yuzhou.domain.entity.Product;
import com.yuzhou.domain.mapper.ArtisanMapper;
import com.yuzhou.domain.mapper.ProductMapper;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import org.springframework.util.StringUtils;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@Tag(name = "匠人", description = "钧瓷匠人、合作社、种植基地")
@RestController
@RequestMapping("/api/artisans")
@RequiredArgsConstructor
public class ArtisanController {

    private final ArtisanMapper artisanMapper;
    private final ProductMapper productMapper;

    @Operation(summary = "匠人/合作社列表，可按类型筛选 CRAFT/FOOD/HERB")
    @GetMapping
    public R<List<Artisan>> list(@RequestParam(required = false) String type) {
        return R.ok(artisanMapper.selectList(Wrappers.<Artisan>lambdaQuery()
                .eq(StringUtils.hasText(type), Artisan::getType, type)
                .orderByAsc(Artisan::getId)));
    }

    @Operation(summary = "匠人详情及其在售商品")
    @GetMapping("/{id}")
    public R<Object> detail(@PathVariable Long id) {
        Artisan artisan = artisanMapper.selectById(id);
        List<Product> products = productMapper.selectList(Wrappers.<Product>lambdaQuery()
                .eq(Product::getArtisanId, id)
                .eq(Product::getStatus, 1));
        java.util.Map<String, Object> map = new java.util.HashMap<>();
        map.put("artisan", artisan);
        map.put("products", products);
        return R.ok(map);
    }
}
