//
//  Shop+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Shop.h"


NS_ASSUME_NONNULL_BEGIN

@interface Shop (CoreDataProperties)

+ (NSFetchRequest<Shop *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, retain) Order *delta2;
@property (nullable, nonatomic, retain) Zed *count9;
@property (nullable, nonatomic, retain) NSSet<Zed *> *i18n;

@end

@interface Shop (CoreDataGeneratedAccessors)

- (void)addI18nObject:(Zed *)value;
- (void)removeI18nObject:(Zed *)value;
- (void)addI18n:(NSSet<Zed *> *)values;
- (void)removeI18n:(NSSet<Zed *> *)values;

@end

NS_ASSUME_NONNULL_END
