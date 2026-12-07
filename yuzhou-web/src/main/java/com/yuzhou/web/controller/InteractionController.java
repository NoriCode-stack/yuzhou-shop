package com.yuzhou.web.controller;

import com.yuzhou.common.result.R;
import com.yuzhou.domain.entity.Review;
import com.yuzhou.service.InteractionService;
import com.yuzhou.service.dto.ReviewDTO;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@Tag(name = "评价与收藏", description = "商品评价、收藏夹")
@RestController
@RequestMapping("/api")
@RequiredArgsConstructor
public class InteractionController extends BaseController {

    private final InteractionService interactionService;

    @Operation(summary = "发表商品评价")
    @PostMapping("/reviews")
    public R<Void> addReview(@RequestHeader(value = "Authorization", required = false) String token,
                             @RequestBody @Valid ReviewDTO dto) {
        interactionService.addReview(currentUserId(token), dto);
        return R.ok("评价成功", null);
    }

    @Operation(summary = "查看商品评价")
    @GetMapping("/reviews/product/{productId}")
    public R<List<Review>> listReview(@PathVariable Long productId) {
        return R.ok(interactionService.listReview(productId));
    }

    @Operation(summary = "收藏商品")
    @PostMapping("/favorites/{productId}")
    public R<Void> addFavorite(@RequestHeader(value = "Authorization", required = false) String token,
                               @PathVariable Long productId) {
        interactionService.addFavorite(currentUserId(token), productId);
        return R.ok("收藏成功", null);
    }

    @Operation(summary = "取消收藏")
    @DeleteMapping("/favorites/{productId}")
    public R<Void> removeFavorite(@RequestHeader(value = "Authorization", required = false) String token,
                                  @PathVariable Long productId) {
        interactionService.removeFavorite(currentUserId(token), productId);
        return R.ok("已取消收藏", null);
    }

    @Operation(summary = "我的收藏列表")
    @GetMapping("/favorites")
    public R<List<Map<String, Object>>> listFavorite(@RequestHeader(value = "Authorization", required = false) String token) {
        return R.ok(interactionService.listFavorite(currentUserId(token)));
    }
}
