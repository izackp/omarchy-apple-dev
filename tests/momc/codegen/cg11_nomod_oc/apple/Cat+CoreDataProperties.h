//
//  Cat+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Cat.h"


NS_ASSUME_NONNULL_BEGIN

@interface Cat (CoreDataProperties)

+ (NSFetchRequest<Cat *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *n;

@end

NS_ASSUME_NONNULL_END
