package com.yuzhou.web.controller;

import com.yuzhou.common.exception.BizException;
import com.yuzhou.common.result.R;
import com.yuzhou.common.util.JwtUtil;
import com.yuzhou.domain.entity.Orders;
import com.yuzhou.domain.entity.Product;
import com.yuzhou.domain.entity.ServiceMessage;
import com.yuzhou.domain.entity.User;
import com.yuzhou.domain.mapper.UserMapper;
import com.yuzhou.service.AdminService;
import com.yuzhou.service.ServiceChatService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import org.springframework.util.StringUtils;
import org.springframework.web.bind.annotation.*;

import java.math.BigDecimal;
import java.util.List;
import java.util.Map;

@Tag(name = "平台管理", description = "数据概览、商品维护、订单发货")
@RestController
@RequestMapping("/api/admin")
@RequiredArgsConstructor
public class AdminController {

    private final AdminService adminService;
    private final ServiceChatService serviceChatService;
    private final UserMapper userMapper;

    private Long requireAdmin(String authorization) {
        if (!StringUtils.hasText(authorization)) {
            throw new BizException("请先登录");
        }
        String token = authorization.startsWith("Bearer ") ? authorization.substring(7) : authorization;
        Long userId;
        try {
            userId = JwtUtil.getUserId(token);
        } catch (Exception e) {
            throw new BizException("登录已失效，请重新登录");
        }
        User user = userMapper.selectById(userId);
        if (user == null || !"ADMIN".equals(user.getRole())) {
            throw new BizException("仅管理员可访问该功能");
        }
        return userId;
    }

    @Operation(summary = "平台数据概览")
    @GetMapping("/stats")
    public R<Map<String, Object>> stats(@RequestHeader("Authorization") String token) {
        requireAdmin(token);
        return R.ok(adminService.stats());
    }

    @Operation(summary = "全部订单列表")
    @GetMapping("/orders")
    public R<List<Orders>> orders(@RequestHeader("Authorization") String token,
                                  @RequestParam(required = false) Integer status) {
        requireAdmin(token);
        return R.ok(adminService.orders(status));
    }

    @Operation(summary = "订单发货")
    @PostMapping("/orders/{id}/ship")
    public R<Void> ship(@RequestHeader("Authorization") String token, @PathVariable Long id) {
        requireAdmin(token);
        adminService.ship(id);
        return R.ok("已标记发货", null);
    }

    @Operation(summary = "商品维护列表")
    @GetMapping("/products")
    public R<List<Product>> products(@RequestHeader("Authorization") String token,
                                     @RequestParam(required = false) String keyword) {
        requireAdmin(token);
        return R.ok(adminService.products(keyword));
    }

    @Operation(summary = "修改商品价格、库存与上架状态")
    @PutMapping("/products/{id}")
    public R<Void> updateProduct(@RequestHeader("Authorization") String token,
                                 @PathVariable Long id,
                                 @RequestParam(required = false) BigDecimal price,
                                 @RequestParam(required = false) Integer stock,
                                 @RequestParam(required = false) Integer status) {
        requireAdmin(token);
        adminService.updateProduct(id, price, stock, status);
        return R.ok("已保存", null);
    }

    @Operation(summary = "客服会话列表")
    @GetMapping("/service/conversations")
    public R<List<Map<String, Object>>> serviceConversations(@RequestHeader("Authorization") String token) {
        requireAdmin(token);
        return R.ok(serviceChatService.conversations());
    }

    @Operation(summary = "某个用户的客服会话详情")
    @GetMapping("/service/messages/{userId}")
    public R<List<ServiceMessage>> serviceMessages(@RequestHeader("Authorization") String token,
                                                   @PathVariable Long userId) {
        requireAdmin(token);
        return R.ok(serviceChatService.listForAdmin(userId));
    }

    @Operation(summary = "客服回复")
    @PostMapping("/service/messages/{userId}")
    public R<ServiceMessage> serviceReply(@RequestHeader("Authorization") String token,
                                          @PathVariable Long userId,
                                          @RequestBody Map<String, String> body) {
        requireAdmin(token);
        return R.ok("已回复", serviceChatService.reply(userId, body.get("content")));
    }
}
