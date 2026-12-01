//
//  LayoutTheme+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".LayoutTheme+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface LayoutTheme (CoreDataProperties)

+ (NSFetchRequest<LayoutTheme *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *activityId;
@property (nullable, nonatomic, copy) NSString *activityName;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *imageUrl;
@property (nonatomic) BOOL isCustom;
@property (nullable, nonatomic, copy) NSString *layoutId;
@property (nullable, nonatomic, copy) NSString *previewUrl;
@property (nonatomic) BOOL showLogo;
@property (nullable, nonatomic, copy) NSString *themeName;
@property (nullable, nonatomic, retain) NSOrderedSet<LayoutThemeAttribute *> *attributes;
@property (nullable, nonatomic, retain) FontAttributes *fontAttributes;
@property (nullable, nonatomic, retain) NSSet<OrderItemProduct *> *orderItemProductList;

@end

@interface LayoutTheme (CoreDataGeneratedAccessors)

- (void)insertObject:(LayoutThemeAttribute *)value inAttributesAtIndex:(NSUInteger)idx;
- (void)removeObjectFromAttributesAtIndex:(NSUInteger)idx;
- (void)insertAttributes:(NSArray<LayoutThemeAttribute *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeAttributesAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInAttributesAtIndex:(NSUInteger)idx withObject:(LayoutThemeAttribute *)value;
- (void)replaceAttributesAtIndexes:(NSIndexSet *)indexes withAttributes:(NSArray<LayoutThemeAttribute *> *)values;
- (void)addAttributesObject:(LayoutThemeAttribute *)value;
- (void)removeAttributesObject:(LayoutThemeAttribute *)value;
- (void)addAttributes:(NSOrderedSet<LayoutThemeAttribute *> *)values;
- (void)removeAttributes:(NSOrderedSet<LayoutThemeAttribute *> *)values;

- (void)addOrderItemProductListObject:(OrderItemProduct *)value;
- (void)removeOrderItemProductListObject:(OrderItemProduct *)value;
- (void)addOrderItemProductList:(NSSet<OrderItemProduct *> *)values;
- (void)removeOrderItemProductList:(NSSet<OrderItemProduct *> *)values;

@end

NS_ASSUME_NONNULL_END
