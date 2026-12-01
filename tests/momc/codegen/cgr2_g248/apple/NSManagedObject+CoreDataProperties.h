//
//  NSManagedObject+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "NSManagedObject+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface NSManagedObject (CoreDataProperties)

+ (NSFetchRequest<NSManagedObject *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) NSTimeInterval ID;
@property (nullable, nonatomic, copy) NSDecimalNumber *delta;
@property (nullable, nonatomic, retain) UIColor *photos7;
@property (nonatomic) float Cap;
@property (nullable, nonatomic, retain) NSSet<Shop *> *value2;
@property (nullable, nonatomic, retain) NSSet<NSManagedObject *> *i18n4;

@end

@interface NSManagedObject (CoreDataGeneratedAccessors)

- (void)addValue2Object:(Shop *)value;
- (void)removeValue2Object:(Shop *)value;
- (void)addValue2:(NSSet<Shop *> *)values;
- (void)removeValue2:(NSSet<Shop *> *)values;

- (void)addI18n4Object:(NSManagedObject *)value;
- (void)removeI18n4Object:(NSManagedObject *)value;
- (void)addI18n4:(NSSet<NSManagedObject *> *)values;
- (void)removeI18n4:(NSSet<NSManagedObject *> *)values;

@end

NS_ASSUME_NONNULL_END
