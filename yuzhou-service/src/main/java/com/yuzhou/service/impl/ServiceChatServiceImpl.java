package com.yuzhou.service.impl;

import com.baomidou.mybatisplus.core.toolkit.Wrappers;
import com.yuzhou.common.exception.BizException;
import com.yuzhou.domain.entity.ServiceMessage;
import com.yuzhou.domain.entity.User;
import com.yuzhou.domain.mapper.ServiceMessageMapper;
import com.yuzhou.domain.mapper.UserMapper;
import com.yuzhou.service.ServiceChatService;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.util.StringUtils;

import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

@Service
@RequiredArgsConstructor
public class ServiceChatServiceImpl implements ServiceChatService {

    private static final int MAX_LEN = 500;

    private final ServiceMessageMapper serviceMessageMapper;
    private final UserMapper userMapper;

    private String check(String content) {
        if (!StringUtils.hasText(content)) {
            throw new BizException("请输入咨询内容");
        }
        String text = content.trim();
        if (text.length() > MAX_LEN) {
            throw new BizException("单条消息不能超过 500 字");
        }
        return text;
    }

    private ServiceMessage save(Long userId, Integer sender, String content) {
        ServiceMessage msg = new ServiceMessage();
        msg.setUserId(userId);
        msg.setSender(sender);
        msg.setContent(content);
        msg.setIsRead(0);
        msg.setCreateTime(LocalDateTime.now());
        serviceMessageMapper.insert(msg);
        return msg;
    }

    /** 只有真实存在且不是管理员的账号才允许发起咨询 */
    private User requireCustomer(Long userId) {
        User user = userMapper.selectById(userId);
        if (user == null) {
            throw new BizException("用户不存在，请重新登录");
        }
        return user;
    }

    @Override
    public ServiceMessage sendByUser(Long userId, String content) {
        requireCustomer(userId);
        return save(userId, 0, check(content));
    }

    @Override
    public ServiceMessage reply(Long userId, String content) {
        requireCustomer(userId);
        return save(userId, 1, check(content));
    }

    @Override
    public List<ServiceMessage> listForUser(Long userId) {
        List<ServiceMessage> list = serviceMessageMapper.selectList(Wrappers.<ServiceMessage>lambdaQuery()
                .eq(ServiceMessage::getUserId, userId)
                .orderByAsc(ServiceMessage::getId));
        markRead(userId, 1);
        return list;
    }

    @Override
    public List<ServiceMessage> listForAdmin(Long userId) {
        List<ServiceMessage> list = serviceMessageMapper.selectList(Wrappers.<ServiceMessage>lambdaQuery()
                .eq(ServiceMessage::getUserId, userId)
                .orderByAsc(ServiceMessage::getId));
        markRead(userId, 0);
        return list;
    }

    /** 把对方发来的消息统一置为已读 */
    private void markRead(Long userId, Integer sender) {
        ServiceMessage patch = new ServiceMessage();
        patch.setIsRead(1);
        serviceMessageMapper.update(patch, Wrappers.<ServiceMessage>lambdaUpdate()
                .eq(ServiceMessage::getUserId, userId)
                .eq(ServiceMessage::getSender, sender)
                .eq(ServiceMessage::getIsRead, 0));
    }

    @Override
    public List<Map<String, Object>> conversations() {
        List<ServiceMessage> all = serviceMessageMapper.selectList(Wrappers.<ServiceMessage>lambdaQuery()
                .orderByAsc(ServiceMessage::getId));
        Map<Long, Map<String, Object>> grouped = new LinkedHashMap<>();
        for (ServiceMessage m : all) {
            Map<String, Object> item = grouped.computeIfAbsent(m.getUserId(), k -> {
                Map<String, Object> map = new HashMap<>();
                map.put("userId", k);
                map.put("unread", 0);
                map.put("total", 0);
                return map;
            });
            item.put("total", (Integer) item.get("total") + 1);
            item.put("lastContent", m.getContent());
            item.put("lastTime", m.getCreateTime());
            item.put("lastSender", m.getSender());
            if (Integer.valueOf(0).equals(m.getSender()) && Integer.valueOf(0).equals(m.getIsRead())) {
                item.put("unread", (Integer) item.get("unread") + 1);
            }
        }
        List<Map<String, Object>> result = new ArrayList<>(grouped.values());
        for (Map<String, Object> item : result) {
            User user = userMapper.selectById((Long) item.get("userId"));
            item.put("nickname", user == null ? "已注销用户" : user.getNickname());
            item.put("username", user == null ? "-" : user.getUsername());
        }
        result.sort((a, b) -> String.valueOf(b.get("lastTime")).compareTo(String.valueOf(a.get("lastTime"))));
        return result;
    }
}
